---
name: remote-mac-whisper
description: 通过已授权的 Apple Silicon Mac（默认 macstudio）用 Whisper large-v3 转写无字幕音视频并回传 SRT。适用于评估两台 Mac 的资源、选择 small/medium/large-v3、通过 SSH 在远端用 MPS 跑转写、处理本地文件或可正常访问的 YouTube 公共音轨，以及把字幕接入后续精读。
---

# 远程 Mac Whisper 转写

交付是**本机可打开、已核对 SHA-256 的 UTF-8 `.srt`**。使用用户已授权的 SSH 主机和 Apple Silicon GPU，不调云端 ASR，不同步音视频到 GitHub。默认主机名 `macstudio`，也可传本机已配置的 DNS 名称或 SSH 别名。自定义登录用户、密钥等留在本机 SSH 配置，不写进 Skill。

## 1. 确认来源、授权和目标

- 已有可用字幕时优先使用字幕。对公共 YouTube 视频，只有用户需要或已授权下载其可访问音轨时才走 URL 模式；本地文件只有在用户允许将该文件传到目标 Mac 时才上传。确认允许使用远端计算及安装依赖（如果需要）。
- 使用机名做连通性检查（`ping -c 1 macstudio` 可选，ICMP 不通不等于 SSH 不通）。初次登记主机名时，先从可信渠道核对 Mac 上的 SSH 主机密钥指纹，再由用户用 `ssh macstudio` 接受已核对的密钥。不要关闭 `StrictHostKeyChecking`、自动接受未知密钥或绕过登录；无法认证就报告阻断。若登录名不同，由用户配置 SSH 的 `User`。
- URL 模式只接受单个 YouTube 视频链接，只请求音频流。`?t=` 是播放锚点，不用于裁剪；如确实只要某段，请先按授权取得对应本地片段。遇到 CAPTCHA、机器人验证、访问限制或下载失败即停止，不改客户端、凭据、代理或下载路径继续尝试。可在用户后来提供自己有权访问的本地媒体时，另走本地文件模式。

## 2. 检查资源与依赖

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

## 3. 转写并回传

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

## 4. 验收和衔接

- 向用户交付本机 SRT 路径、模型与设备、字幕条数、首尾时间，以及哪些地方还需要抽听。自动验收只能检查文件完整性与结构，不能证明专名、口述数字或语种正确；音轨开头/结尾的静音也可能让字幕短于媒体。
- 抽看首/中/尾，回查用户给的时间点；陌生专名、数字和换说话者时优先试听。不要把 ASR 标成官方字幕。交付后如用户要求精读，把该本地 SRT 传给 `video-transcript-deep-dive` 的本地字幕流程；不把英文分析当作原始字幕。
- 进一步诊断见 [运行说明](references/operations.md)。
