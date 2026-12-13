#!/usr/bin/env python3
"""Transcribe one authorized input with OpenAI Whisper on an Apple Silicon Mac."""
from __future__ import annotations

import argparse
import hashlib
import os
from pathlib import Path
import re
import shlex
import subprocess
import sys
import tempfile
from urllib.parse import parse_qs, urlsplit

REMOTE_SCRIPT = Path(__file__).with_name('remote.sh')
HOST = re.compile(r'[A-Za-z0-9](?:[A-Za-z0-9.-]{0,251}[A-Za-z0-9])?')
JOB = re.compile(r'/(?:[A-Za-z0-9_.-]+/)+remote-mac-whisper/job\.[A-Za-z0-9]{10}')
VIDEO_ID = re.compile(r'[A-Za-z0-9_-]{11}')
SHA256 = re.compile(r'[0-9a-f]{64}')
TIME = r'\d{2,}:\d{2}:\d{2},\d{3}'
CUE_TIME = re.compile(rf'({TIME}) --> ({TIME})')
MODELS = ('small', 'medium', 'large-v3', 'large-v3-turbo')


def hostname(value):
    if not HOST.fullmatch(value) or '..' in value or not any(c.isalpha() for c in value):
        raise argparse.ArgumentTypeError('使用 DNS 主机名或 SSH 别名，不接收 IP 或用户名')
    return value


def youtube_url(value):
    try:
        url = urlsplit(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError('不是有效的视频链接') from exc
    host = url.netloc.lower()
    if url.scheme == 'https' and host == 'youtu.be':
        video_id = url.path.removeprefix('/')
    elif url.scheme == 'https' and host in ('youtube.com', 'www.youtube.com', 'm.youtube.com') and url.path == '/watch':
        ids = parse_qs(url.query, keep_blank_values=True).get('v', [])
        video_id = ids[0] if len(ids) == 1 else ''
    else:
        video_id = ''
    if not VIDEO_ID.fullmatch(video_id):
        raise argparse.ArgumentTypeError('只接受单个 HTTPS YouTube 视频链接')
    return 'https://www.youtube.com/watch?v=' + video_id


def language_code(value):
    if value != 'auto' and not re.fullmatch('[a-z]{2,3}', value):
        raise argparse.ArgumentTypeError('请输入 Whisper 语言代码，例如 zh / en，或 auto')
    return value


def timestamp_ms(value):
    hours, minutes, seconds, ms = map(int, re.split('[:,]', value))
    if minutes >= 60 or seconds >= 60:
        raise ValueError('SRT 时间码的分、秒必须小于 60')
    return ((hours * 60 + minutes) * 60 + seconds) * 1000 + ms


def validate_srt(data):
    text = data.decode('utf-8-sig').replace('\r\n', '\n').strip()
    if not text or '\x00' in text:
        raise ValueError('SRT 字幕为空或不是有效文本')
    blocks = re.split(r'\n[ \t]*\n', text)
    first = last = None
    prev = -1
    for index, block in enumerate(blocks, 1):
        lines = block.splitlines()
        if len(lines) < 3 or lines[0] != str(index) or not any(line.strip() for line in lines[2:]):
            raise ValueError(f'SRT 第 {index} 条序号、内容或分段异常')
        interval = CUE_TIME.fullmatch(lines[1])
        if not interval:
            raise ValueError(f'SRT 第 {index} 条时间码格式不正确')
        start, end = interval.groups()
        start_ms, end_ms = timestamp_ms(start), timestamp_ms(end)
        if start_ms < prev or end_ms <= start_ms:
            raise ValueError(f'SRT 第 {index} 条时间未按起点排序，或结束不晚于起点')
        prev = start_ms
        if first is None:
            first = start
        if last is None or end_ms > timestamp_ms(last):
            last = end
    return len(blocks), first, last


def ssh_options(args):
    options = ['-oBatchMode=yes', '-oStrictHostKeyChecking=yes', '-oConnectTimeout=10', '-oServerAliveInterval=30', '-oServerAliveCountMax=3']
    if args.ssh_config:
        options += ['-F', str(args.ssh_config.expanduser().resolve(strict=True))]
    return options


def remote(args, *arguments, capture=False):
    command = shlex.join(['bash', '-s', '--', *arguments])
    result = subprocess.run(['ssh', '-T', *ssh_options(args), args.host, command],
                            input=REMOTE_SCRIPT.read_text(encoding='utf-8'), text=True,
                            stdout=subprocess.PIPE if capture else None, check=True)
    return result.stdout.strip() if capture else None


def copy(args, source, destination):
    # OpenSSH SCP uses SFTP by default on supported macOS versions; no legacy SCP override.
    subprocess.run(['scp', *ssh_options(args), str(source), str(destination)], check=True)


def transcribe(args):
    output = args.output.expanduser()
    if output.suffix.lower() != '.srt':
        raise ValueError('输出文件名必须以 .srt 结尾')
    output = output.parent.resolve(strict=True) / output.name
    if os.path.lexists(output):
        raise FileExistsError('目标 SRT 已存在，拒绝覆盖')
    media = args.file.expanduser().resolve(strict=True) if args.file else None
    if media is not None and (not media.is_file() or media.stat().st_size == 0):
        raise ValueError('本地输入必须是非空普通文件')
    kind = 'file' if media is not None else 'url'
    job = remote(args, 'create', args.device, kind, capture=True)
    if not JOB.fullmatch(job) or any(part in ('.', '..') for part in job.split('/')):
        raise RuntimeError('远端没有返回可安全用于 SCP 的任务路径；停止，请核对远端输出和 HOME 命名')
    print(f'已创建远端专用任务目录（{args.host}）', flush=True)
    try:
        if media is not None:
            copy(args, media, f'{args.host}:{job}/media/upload')
        run_args = [job, args.model, args.device, args.language, kind]
        if args.url:
            run_args.append(args.url)
        expected = remote(args, 'run', *run_args, capture=True)
        if not SHA256.fullmatch(expected):
            raise RuntimeError('远端未返回合法的 SHA-256')
        with tempfile.TemporaryDirectory(prefix='.whisper-', dir=output.parent) as directory:
            received = Path(directory) / 'received.srt'
            copy(args, f'{args.host}:{job}/speech.srt', received)
            data = received.read_bytes()
            if hashlib.sha256(data).hexdigest() != expected:
                raise ValueError('回传字幕的 SHA-256 与远端不一致')
            count, first, last = validate_srt(data)
            received.chmod(0o600)
            # An atomic no-clobber publish on the output filesystem, even if another process races.
            os.link(received, output)
        print(f'SRT：{output}\n模型/设备：{args.model}/{args.device}\n字幕：{count} 条，{first} → {last}\nSHA-256：{expected}', flush=True)
    finally:
        try:
            remote(args, 'clean', job)
        except (OSError, subprocess.CalledProcessError, KeyboardInterrupt):
            print(f'未能确认远端任务目录已清理，请在 {args.host} 上核对该单一目录：{job}', file=sys.stderr)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--host', type=hostname, default='macstudio', help='已信任的 DNS 主机名或 SSH 别名')
    parser.add_argument('--ssh-config', type=Path, help='可选的本地 SSH 配置（不会上传）')
    actions = parser.add_subparsers(dest='action', required=True)
    actions.add_parser('probe', help='检查远端硬件、依赖和 MPS')
    run = actions.add_parser('transcribe', help='转写并验收一份字幕')
    sources = run.add_mutually_exclusive_group(required=True)
    sources.add_argument('--url', type=youtube_url, help='一个有权取音轨的公共 YouTube 视频')
    sources.add_argument('--file', type=Path, help='经授权可以上传到远端 Mac 的音视频')
    run.add_argument('--model', choices=MODELS, default='large-v3')
    run.add_argument('--device', choices=('mps', 'cpu'), default='mps')
    run.add_argument('--language', type=language_code, default='auto')
    run.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    try:
        if args.action == 'probe':
            remote(args, 'probe')
        else:
            transcribe(args)
    except KeyboardInterrupt:
        print('已中断。', file=sys.stderr)
        return 130
    except subprocess.CalledProcessError as exc:
        print(f'{exc.cmd[0]} 返回错误 {exc.returncode}；请查看前面的本地诊断，不要绕过访问验证。', file=sys.stderr)
        return 1
    except (OSError, RuntimeError, ValueError) as exc:
        print(f'停止：{exc}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
