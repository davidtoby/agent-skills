# Operations and Troubleshooting / 运行说明与故障处理

[English](#english) · [简体中文](#简体中文)

## English

### Use hostnames for SSH

`macstudio` is an example hostname, not a domain that resolves on every network. If your environment uses a different name, pass a verified DNS hostname or SSH alias via `--host`. Do not commit local IP addresses, login names, key paths, media URLs, subtitles, host fingerprints, or transcription logs to a public repository. The script does not modify SSH configuration or auto-accept host keys.

- **Hostname resolves but SSH reports `Host key verification failed`:** DNS resolution does not establish server identity. Ask the user to verify the key for that hostname. The administrator can read the public key fingerprint locally on the remote Mac (for example, `ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub`); the user can then register the verified host from their terminal using the normal OpenSSH procedure. If a known host's key unexpectedly changes, investigate the cause before removing the existing entry.
- **Keyboard-interactive authentication, Keychain, or other login failures:** have the user finish their setup and authenticate from the terminal first. The script uses `BatchMode=yes` and does not request or store passwords. Use `--ssh-config` to point at an existing SSH configuration shared by `ssh` and `scp`. Do not upload or commit it to troubleshoot.
- **Homebrew is installed at a nonstandard path:** add its binary directory to the remote non-interactive shell's `PATH`. The transcription script also checks common Homebrew locations. The probe finds the Python interpreter from Whisper's shebang (or the `python3` on `PATH`) and checks PyTorch in that environment.

### Troubleshooting

| Symptom | What to do |
|---|---|
| Only a video link is available and there are no usable subtitles | Confirm the user permits fetching audio and the video is accessible. URL mode fetches audio only and does not fall back to a combined audio/video download or bypass verification. |
| GPU use is low, or there is a warning that FP16 is unavailable on CPU | Check the `--device` used for this run. Once the MPS probe passes, the default is MPS and FP32. CPU must be selected explicitly and is usually slower. |
| MPS is unavailable, runs out of memory, or reports an operator error | Check native Apple Silicon Python, PyTorch, and memory pressure; retry with a smaller model and short sample. Do not disable host or system security settings. |
| The first run seems stalled | Distinguish model download or initialization from transcription. Check free space and the model cache on the authorized remote Mac. Do not launch the same large job again. Report the block if access to the model download is restricted. |
| Decoding fails | Check that there is at least one audio track and the actual media format is decodable. The script selects the first audio track. If you need another track, have the user choose it and prepare that input. |
| Empty subtitles or short time coverage | Check for silence, the wrong track, or an incorrect language. Listen to the recording and check its middle; do not force the final cue to match the total media length. |
| File return fails or the local destination already exists | The script will not overwrite the existing file. Restore SSH connectivity and choose a new destination. The script attempts to remove its own remote job directory; if it cannot, handle only the path it reports. |

`--language auto` relies on model language detection, which can be unreliable on mixed-language or short clips. Parallel jobs compete for shared memory and GPU time. Process multiple files sequentially first, and use observed resource use to decide whether to run jobs concurrently. Do not promise future completion times based on GPU utilization or a single benchmark.

## 简体中文

### SSH 仅用机名

`macstudio` 是调用示例中的主机名，不是所有网络都能解析的通用域名。若你的环境用别的名字，请使用经过核对的 DNS 名称或 SSH 别名，并用 `--host` 显式指定。不要把局域网地址、登录名、密钥路径、素材 URL、字幕、主机指纹或转写日志提交到公开仓库。脚本不会修改 SSH 配置，也不会自动接受主机密钥。

- 名称已解析但 SSH 报 `Host key verification failed`：名称解析不证明服务器身份。让用户核对新名称对应的主机密钥。管理员可在远端 Mac 本机读取公钥指纹（如 `ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub`），再由用户从自己终端按常规 OpenSSH 流程登记主机名。已登记名称的密钥突然变化时，先查原因，不直接删除旧条目。
- 键盘交互、钥匙串或登录失败：先从终端完成用户配置及认证，脚本使用 `BatchMode=yes`，不索要或存储密码。`--ssh-config` 指向用户已有的 SSH 配置，`ssh` 和 `scp` 会使用同一配置；不要为排错将其提交或上传。
- 如果 Homebrew 装在非标准路径，把其二进制目录配置到远端非交互 shell 的 `PATH`。转换脚本会额外查常见 Homebrew 路径；它从 Whisper 脚本的 Python shebang（或 `PATH` 的 `python3`）探测相同环境中的 PyTorch。

### 故障处理

| 表现 | 处理 |
|---|---|
| 无可用字幕，但只给了视频链接 | 先确认用户允许取音轨、视频可正常访问。URL 路径只收音频，不回退下载合并音视频，也不绕过验证 |
| 几乎没 GPU 占用或看到 CPU 上不支持 FP16 | 对照本次使用的 `--device`；探针通过后默认走 MPS 和 FP32；CPU 需要明确选择且通常更慢 |
| MPS 不可用、OOM 或算子报错 | 检查 Apple Silicon 原生 Python、PyTorch 和内存压力；用较小模型与短样本复试。不要关闭主机或系统安全设置 |
| 第一次开跑看似停住 | 区分模型下载/初始化与转写；在已授权远端检查磁盘和模型缓存，不重复启动大任务。若模型地址被限制，报告阻断 |
| 编解码失败 | 确认文件至少有一条音轨以及实际格式可解码；脚本选择第一条音轨。如要别的音轨，先由用户选定并准备输入 |
| 空字幕或字幕跨度短 | 有可能是静音、错误音轨或语种；试听并抽查中段，不把末条时间硬凑成视频总时长 |
| 回传失败或本机目标已存在 | 原文件不覆盖；修好 SSH 连接并选择新目标。脚本尽力清理自己创建的任务目录，无法清理时只处理它报告的路径 |

`--language auto` 依赖模型自动识别，混合语种和短片容易误判。多任务会争用共享内存和 GPU；需要处理多份时优先串行，按实测决定是否并发。不要用显卡使用率或一次跑速承诺未来任务耗时。
