#!/bin/bash
# Streamed to the authorized host by transcribe.py. Progress goes to stderr.
set -euo pipefail
umask 077
export PATH="$PATH:/opt/homebrew/bin:/usr/local/bin"
export LC_ALL=C
root="$HOME/.cache/remote-mac-whisper"

die() { printf '远端：%s\n' "$*" >&2; exit 1; }

apple_silicon() {
  [[ "$(uname -s)" == Darwin && "$(uname -m)" == arm64 ]] || die '需要原生 arm64 macOS 环境'
}

whisper_python() {
  local cmd line interpreter
  cmd=$(command -v whisper) || die '缺少 openai-whisper；请在授权后用 Homebrew 安装'
  IFS= read -r line < "$cmd" || die '无法读取 Whisper 的解释器路径'
  interpreter=${line#\#!}
  if [[ "$line" == '#!'* && "$interpreter" == /*/python* && "$interpreter" != *' '* && -x "$interpreter" ]]; then
    printf '%s\n' "$interpreter"
  elif [[ "$line" == '#!/usr/bin/env python3' || "$line" == '#!/usr/bin/env python' ]]; then
    command -v "${line##* }" || die 'Whisper 所用的 Python 不可用'
  else
    die '无法确认 Whisper 所用的 Python；请使用 Homebrew 的 openai-whisper CLI 或标准 Python 入口'
  fi
}

check_runtime() {
  local device=$1 python
  command -v ffmpeg >/dev/null || die '缺少 FFmpeg'
  python=$(whisper_python)
  if [[ "$device" == mps ]]; then
    "$python" -c 'import torch; assert torch.backends.mps.is_available(), "MPS unavailable"; assert torch.zeros(1, device="mps").cpu().item() == 0' \
      || die 'MPS 运算自检失败；停止，不自动回退到 CPU'
  elif [[ "$device" == cpu ]]; then
    "$python" -c 'import torch' || die '无法导入 PyTorch'
  else
    die '未知设备'
  fi
}

use_job() {
  job=$1
  local name=${job##*/}
  [[ "$job" == "$root/$name" && "$name" =~ ^job\.[a-zA-Z0-9]{10}$ && -d "$job" && ! -L "$job" && ! -L "$root" ]] || die '任务目录不匹配'
}

mode=${1:-}
shift
case "$mode" in
  probe)
    apple_silicon
    printf '机型：%s (%s)\n' "$(sysctl -n machdep.cpu.brand_string 2>/dev/null || sysctl -n hw.model)" "$(uname -m)"
    sysctl -n hw.memsize | awk '{printf "总内存：%.0f GiB\n", $1/1073741824}'
    df -kP "$HOME" | awk 'NR==2 {printf "用户目录所在磁盘可用：%.1f GiB\n", $4/1048576}'
    for tool in ffmpeg yt-dlp whisper; do
      if command -v "$tool" >/dev/null; then printf '%s：可用\n' "$tool"; else printf '%s：缺少\n' "$tool"; fi
    done
    for model in small medium large-v3 large-v3-turbo; do
      [[ ! -s "${XDG_CACHE_HOME:-$HOME/.cache}/whisper/$model.pt" ]] || printf '模型缓存：%s\n' "$model"
    done
    check_runtime mps
    printf 'MPS 张量测试：通过\n'
    ;;
  create)
    apple_silicon
    device=$1
    kind=$2
    check_runtime "$device"
    if [[ "$kind" == url ]]; then command -v yt-dlp >/dev/null || die '缺少 yt-dlp'; fi
    [[ ! -L "$root" ]] || die '任务缓存根目录不能是符号链接'
    mkdir -p "$root"
    job=$(mktemp -d "$root/job.XXXXXXXXXX")
    mkdir -m 700 "$job/media"
    printf '%s\n' "$job"
    ;;
  run)
    use_job "$1"
    model=$2 device=$3 language=$4 kind=$5
    case "$model" in small|medium|large-v3|large-v3-turbo) ;; *) die '未知模型';; esac
    case "$device" in cpu|mps) ;; *) die '未知设备';; esac
    [[ "$language" == auto || "$language" =~ ^[a-z]{2,3}$ ]] || die '语言代码不合法'
    [[ -d "$job/media" && ! -L "$job/media" ]] || die '临时音轨目录不可用'
    if [[ "$kind" == url ]]; then
      url=$6
      [[ "$url" =~ ^https://www\.youtube\.com/watch\?v=[a-zA-Z0-9_-]{11}$ ]] || die '不支持的 URL'
      printf '获取可访问的单条音轨（不下载视频）…\n' >&2
      if ! yt-dlp --ignore-config --no-playlist --retries 0 --fragment-retries 0 --extractor-retries 0 \
          -f bestaudio -o "$job/media/source.%(ext)s" -- "$url" >&2; then
        die '获取音轨失败；停止，不尝试绕过访问限制或切换客户端'
      fi
      shopt -s nullglob
      inputs=("$job"/media/source.*)
      [[ ${#inputs[@]} == 1 ]] || die '没找到唯一的下载音轨'
      input=${inputs[0]}
    elif [[ "$kind" == file ]]; then
      input="$job/media/upload"
    else
      die '未知输入类型'
    fi
    [[ -s "$input" && -f "$input" ]] || die '音轨不存在或为空'
    printf 'FFmpeg 提取首个音轨并转为单声道 16 kHz PCM…\n' >&2
    ffmpeg -nostdin -loglevel error -n -protocol_whitelist file,pipe -i "$input" -map '0:a:0' -vn -sn -dn \
      -ac 1 -ar 16000 -c:a pcm_s16le "$job/media/speech.wav"
    args=(--model "$model" --device "$device" --fp16 False --output_format srt --task transcribe --output_dir "$job" --verbose False)
    if [[ "$language" != auto ]]; then args+=(--language "$language"); fi
    printf 'Whisper 启动：%s / %s，语言 %s…\n' "$model" "$device" "$language" >&2
    whisper "$job/media/speech.wav" "${args[@]}" >&2
    [[ -s "$job/speech.srt" ]] || die 'Whisper 未生成非空字幕'
    shasum -a 256 "$job/speech.srt" | awk '{print $1}'
    ;;
  clean)
    use_job "$1"
    rm -rf -- "$job"
    ;;
  *) die '未知模式';;
esac
