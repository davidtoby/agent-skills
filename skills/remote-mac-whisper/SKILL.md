---
name: remote-mac-whisper
description: Transcribe unsubtitled audio or video with Whisper on an authorized Apple Silicon Mac and return a verified SRT. Use for SSH/MPS checks, small/medium/large-v3 model selection, local files or accessible public YouTube audio, and downstream transcript analysis. 在已授权的 Apple Silicon Mac 上用 Whisper 转写无字幕音视频并回传经校验的 SRT。适用于 SSH/MPS 检查、small/medium/large-v3 选型、本地文件或可正常访问的 YouTube 公共音轨，以及后续字幕精读。
---

# Remote Mac Whisper Transcription / 远程 Mac Whisper 转写

[English](#english) · [简体中文](#简体中文)

## English

Deliver a **local UTF-8 `.srt` file verified with SHA-256**. Use the user's authorized SSH host and its Apple Silicon GPU. Do not send media to a cloud transcription service or sync media to GitHub. The default hostname is `macstudio`; use a locally configured DNS name or SSH alias if different. Keep custom usernames and keys in the user's existing SSH configuration, not in the skill.

### 1. Confirm the source, permission, and goal

- Prefer existing usable subtitles. For public YouTube videos, use URL mode only when the user needs or has authorized downloading the accessible audio track. Upload a local file only with permission to transfer that file to the target Mac. Confirm permission to use the remote Mac and to install any missing dependencies before installing them.
- Check connectivity by hostname (`ping -c 1 macstudio` is optional; an ICMP failure does not mean SSH is unavailable). For an unfamiliar hostname, verify the Mac's SSH host-key fingerprint through a trusted source first. Have the user run `ssh macstudio` and accept only the verified key. Do not disable `StrictHostKeyChecking`, auto-accept unknown keys, or bypass login. If authentication fails, report the block. If the username differs, have the user set SSH's `User` option.
- URL mode accepts one YouTube video link and requests only the audio stream. `?t=` is a playback anchor, not a trim instruction. If the user wants only an excerpt, first obtain the relevant local clip with permission. Stop on CAPTCHA, bot verification, access restrictions, or download failure. Do not try another client, credential, proxy, or download path. If the user later provides local media they have permission to access, process it separately in local-file mode.

### 2. Check resources and dependencies

The local Mac needs Python 3.9+ and OpenSSH (SCP uses SFTP). Run `sysctl -n hw.memsize` for total RAM, `memory_pressure` for current memory pressure, and `df -h "$HOME"` for free disk space. Total RAM is not available RAM; CPU and GPU share memory on Apple Silicon. Probe the remote Mac for macOS/arm64, model, memory, free disk space, tools, PyTorch/MPS, and cached model weights:

```bash
python3 scripts/transcribe.py --host macstudio probe
```

If dependencies are missing, and only if the user has authorized installation, use existing Homebrew on the **remote Mac**: `brew install ffmpeg openai-whisper`; URL mode also needs `brew install yt-dlp`. If Homebrew is absent, have the user follow the official installation steps; the script neither installs dependencies nor escalates privileges. The first run with a given Whisper model downloads its weights to the remote cache. Subsequent runs usually reuse the weights.

| Situation | Start with |
|---|---|
| High memory pressure, a quick pipeline check, or a rough draft | `small`; listen to difficult samples before switching to a larger model |
| Roughly 32–36 GB of total RAM with room to spare | `medium` is a practical starting point; compare against `large-v3-turbo` when speed matters and judge quality on a sample |
| A large-memory remote Mac and a final draft involving Mandarin, proper names, or long recordings | Use `large-v3` after the MPS probe passes; estimate runtime and quality on a short sample first |

These are not minimum hardware requirements or timing guarantees. In one test on an M2 Ultra with 64 GB of RAM, cached `large-v3` with MPS and `--fp16 False` transcribed roughly 30 minutes of Mandarin audio in about 8 minutes, excluding download, environment setup before the first model load, and file return. If the default MPS path fails, diagnose it rather than silently falling back to CPU. If the user accepts the longer runtime, explicitly choose `--device cpu --model small` or `--device cpu --model medium`.

### 3. Transcribe and return the file

Run these commands from the skill directory. The user may choose another filename, but the output directory must already exist. Choose one input. Set `--language zh` for Mandarin, use the appropriate language code otherwise, or select `auto`.

```bash
# With permission, transfer a local file only to the authorized Mac.
python3 scripts/transcribe.py --host macstudio transcribe \
  --file "$HOME/Downloads/recording.mp4" --language zh \
  --model large-v3 --output "$HOME/Downloads/recording.srt"

# Set YOUTUBE_URL to one public video the user has permission to process.
# Do not include the actual URL in the published skill.
python3 scripts/transcribe.py --host macstudio transcribe \
  --url "$YOUTUBE_URL" --language zh \
  --model large-v3 --output "$HOME/Downloads/transcript.srt"
```

The script creates a remote job directory accessible only to the current user. It fetches the audio stream or uploads the local file, converts the audio to 16 kHz mono PCM with FFmpeg, and runs Whisper with `--device mps --fp16 False --output_format srt --task transcribe`. Keep the process observable. For long jobs, use the host's background task mechanism and wait for its completion notification instead of repeatedly starting the same job. The script retrieves the SRT via SCP, checks cue structure and timing and verifies the content hash, then creates the local output without overwriting an existing file. Normal completion removes the remote job directory but retains cached weights. If a network loss or reboot prevents cleanup, verify and handle only the reported job directory; do not delete the entire cache.

### 4. Verify and hand off

- Report the local SRT path, model and device, cue count, first and last timestamps, and any places that still need listening. Automated checks confirm file integrity and structure, not proper names, spoken numbers, or language identification. Silence at the beginning or end can make subtitle coverage shorter than the media duration.
- Spot-check the start, middle, and end and verify any timestamps the user supplied. Prioritize unfamiliar names, numbers, and speaker changes. Do not label ASR as official subtitles. If the user asks for deeper analysis, pass the local SRT to the local-subtitle workflow in `video-transcript-deep-dive`; do not treat an English analysis as the source subtitles.
- See [Operations and troubleshooting in English](references/operations.md#english).

## 简体中文

交付是**本机可打开、已核对 SHA-256 的 UTF-8 `.srt`**。使用用户已授权的 SSH 主机和 Apple Silicon GPU，不调云端 ASR，不同步音视频到 GitHub。默认主机名 `macstudio`，也可传本机已配置的 DNS 名称或 SSH 别名。自定义登录用户、密钥等留在本机 SSH 配置，不写进 Skill。

### 1. 确认来源、授权和目标

- 已有可用字幕时优先使用字幕。对公共 YouTube 视频，只有用户需要或已授权下载其可访问音轨时才走 URL 模式；本地文件只有在用户允许将该文件传到目标 Mac 时才上传。确认允许使用远端计算及安装依赖（如果需要）。
- 使用机名做连通性检查（`ping -c 1 macstudio` 可选，ICMP 不通不等于 SSH 不通）。初次登记主机名时，先从可信渠道核对 Mac 上的 SSH 主机密钥指纹，再由用户用 `ssh macstudio` 接受已核对的密钥。不要关闭 `StrictHostKeyChecking`、自动接受未知密钥或绕过登录；无法认证就报告阻断。若登录名不同，由用户配置 SSH 的 `User`。
- URL 模式只接受单个 YouTube 视频链接，只请求音频流。`?t=` 是播放锚点，不用于裁剪；如确实只要某段，请先按授权取得对应本地片段。遇到 CAPTCHA、机器人验证、访问限制或下载失败即停止，不改客户端、凭据、代理或下载路径继续尝试。可在用户后来提供自己有权访问的本地媒体时，另走本地文件模式。

### 2. 检查资源与依赖

本机需要 Python 3.9+ 和 OpenSSH（SCP 使用 SFTP）。在本机用 `sysctl -n hw.memsize` 查看总内存、`memory_pressure` 看实时压力、`df -h "$HOME"` 查磁盘。总内存不是可用内存，Apple Silicon 的 GPU 和 CPU 共用内存。远端探针会检查 macOS/arm64、机型、内存、剩余磁盘、工具、PyTorch/MPS 及本地模型缓存：

```bash
python3 scripts/transcribe.py --host macstudio probe
```

缺少依赖时，当且仅当用户授权安装，在**远端 Mac**使用其已有 Homebrew：`brew install ffmpeg openai-whisper`；URL 路径另需 `brew install yt-dlp`。如还没 Homebrew，让用户走官方安装流程，脚本不会自行安装或提权。首次运行指定模型时 Whisper 会下载权重至远端缓存；重跑通常无需重新下载。

| 场景 | 首选 |
|---|---|
| 内存压力高、只想验证链路、需要快速粗稿 | `small`；抽听难点后再决定是否升级 |
| 总内存约 32–36 GB 且还能腾出资源 | `medium` 是稳妥起点；`large-v3-turbo` 可作为重速度的对照，质量由样本决定 |
| 大内存远端，重点是普通话、专名或较长素材的最终稿 | 在 MPS 探针通过后用 `large-v3`；先用短样本估计时间和识别质量 |

这些不是硬件最低配置或耗时保证。一次实测在 M2 Ultra、64 GB 的 Mac 上，用已缓存的 large-v3、MPS 和 `--fp16 False`，约 30 分钟中文音频的转写用时约 8 分钟（不含下载、首轮模型加载前的环境准备和回传）。若默认 MPS 不通，先诊断，不无声回退到 CPU；用户接受更长时间后才显式采用 `--device cpu --model small` 或 `medium`。

### 3. 转写并回传

从本 Skill 目录运行，用户可替换输出文件名。输出目录需已存在。输入二选一；中文用 `--language zh`，否则选对应语言代码或 `auto`。

```bash
# 不公开上传本地文件；经同意后只传到已授权 Mac
python3 scripts/transcribe.py --host macstudio transcribe \
  --file "$HOME/Downloads/recording.mp4" --language zh \
  --model large-v3 --output "$HOME/Downloads/recording.srt"

# 链接由调用者设置为有权处理的单个公共视频；它不会写入发布物
python3 scripts/transcribe.py --host macstudio transcribe \
  --url "$YOUTUBE_URL" --language zh \
  --model large-v3 --output "$HOME/Downloads/transcript.srt"
```

脚本创建仅当前用户可访问的远端任务目录，获取音轨或上传本地文件，用 FFmpeg 做 16 kHz 单声道 PCM，再用 Whisper `--device mps --fp16 False --output_format srt --task transcribe`。保持进程可观察；长任务交给宿主的后台任务机制，并等待完成通知，避免反复起同一任务。通过 SCP 回收 SRT，逐项检查格式/时间轴和内容哈希，再创建本地输出；不会覆盖已有文件。远端任务目录正常结束时清理，模型缓存保留。断网或远端重启可能令清理失败，按脚本报告的单个任务目录人工核对后处理，不删整个缓存。

### 4. 验收和衔接

- 向用户交付本机 SRT 路径、模型与设备、字幕条数、首尾时间，以及哪些地方还需要抽听。自动验收只能检查文件完整性与结构，不能证明专名、口述数字或语种正确；音轨开头/结尾的静音也可能让字幕短于媒体。
- 抽看首/中/尾，回查用户给的时间点；陌生专名、数字和换说话者时优先试听。不要把 ASR 标成官方字幕。交付后如用户要求精读，把该本地 SRT 传给 `video-transcript-deep-dive` 的本地字幕流程；不把英文分析当作原始字幕。
- 进一步诊断见 [简体中文运行说明](references/operations.md#简体中文)。
