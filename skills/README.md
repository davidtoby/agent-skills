# Skills catalog

This directory contains the source-of-truth skill folders for the GitHub repository snapshot.

## Local/remote sync note

- Local canonical library: `~/.agents/skills/`
- This GitHub repo is the publish/share/backup companion snapshot.
- Conflict rule: **GitHub remote wins on path conflicts**; resolved changes should sync back to local.
- New validated local skills should be copied here, then packaged and indexed.

## Remote transcription

- [`remote-mac-whisper`](./remote-mac-whisper/) — Apple Silicon Whisper over SSH with verified SRT return / 远程转写并回传经校验的 SRT。 [English guide](./remote-mac-whisper/SKILL.md#english) · [简体中文指南](./remote-mac-whisper/SKILL.md#简体中文)

## Package list

<!-- package-list:start -->
- `../packages/academic-paper-to-chinese-insight-pdf.skill`
- `../packages/agent-skills-frontmatter-compatibility.skill`
- `../packages/agent-skills-repo-publishing.skill`
- `../packages/andrej-karpathy-perspective.skill`
- `../packages/beautiful-feishu-card.skill`
- `../packages/beautiful-feishu-whiteboard.skill`
- `../packages/chinese-pdf-report.skill`
- `../packages/chinese-video-transcribe-pdf.skill`
- `../packages/claude-code-litellm-gateway.skill`
- `../packages/consulting-pdf-from-youtube.skill`
- `../packages/dogfood.skill`
- `../packages/elon-musk-perspective.skill`
- `../packages/feishu-approval-fallback.skill`
- `../packages/feishu-websocket-stability.skill`
- `../packages/feynman-perspective.skill`
- `../packages/find-skills.skill`
- `../packages/github-auth-recovery.skill`
- `../packages/hermes-agent-litellm-vertex-gateway.skill`
- `../packages/huashu-design.skill`
- `../packages/huashu-nuwa.skill`
- `../packages/humanizer-zh.skill`
- `../packages/ilya-sutskever-perspective.skill`
- `../packages/lark-approval.skill`
- `../packages/lark-apps.skill`
- `../packages/lark-attendance.skill`
- `../packages/lark-base.skill`
- `../packages/lark-calendar.skill`
- `../packages/lark-contact.skill`
- `../packages/lark-doc.skill`
- `../packages/lark-drive.skill`
- `../packages/lark-event.skill`
- `../packages/lark-im.skill`
- `../packages/lark-mail.skill`
- `../packages/lark-markdown.skill`
- `../packages/lark-minutes.skill`
- `../packages/lark-note.skill`
- `../packages/lark-okr.skill`
- `../packages/lark-openapi-explorer.skill`
- `../packages/lark-shared.skill`
- `../packages/lark-sheets.skill`
- `../packages/lark-skill-maker.skill`
- `../packages/lark-slides.skill`
- `../packages/lark-task.skill`
- `../packages/lark-vc.skill`
- `../packages/lark-vc-agent.skill`
- `../packages/lark-whiteboard.skill`
- `../packages/lark-wiki.skill`
- `../packages/lark-workflow-meeting-summary.skill`
- `../packages/lark-workflow-standup-report.skill`
- `../packages/litellm-vertex-gemini-local-gateway.skill`
- `../packages/litellm-vertex-proxy-repair.skill`
- `../packages/london-reception-admissions.skill`
- `../packages/macos-disk-cleanup.skill`
- `../packages/mrbeast-perspective.skill`
- `../packages/munger-perspective.skill`
- `../packages/naval-perspective.skill`
- `../packages/openclaw-feishu-bot-troubleshooting.skill`
- `../packages/openclaw-litellm-gemini-gateway.skill`
- `../packages/opencode-litellm-gemini-provider.skill`
- `../packages/output-workspace-cleanup.skill`
- `../packages/paul-graham-perspective.skill`
- `../packages/precise-bilingual-subtitle.skill`
- `../packages/remote-mac-whisper.skill`
- `../packages/steve-jobs-perspective.skill`
- `../packages/steve-jobs-skill.skill`
- `../packages/sun-yuchen-perspective.skill`
- `../packages/sync-shared-skills-repo.skill`
- `../packages/taleb-perspective.skill`
- `../packages/trump-perspective.skill`
- `../packages/video-bilingual-subtitle-delivery.skill`
- `../packages/video-transcript-deep-dive.skill`
- `../packages/x-mastery-mentor.skill`
- `../packages/youtube-bilingual-subtitle-delivery.skill`
- `../packages/yuanbao.skill`
- `../packages/zhang-yiming-perspective.skill`
- `../packages/zhangxuefeng-perspective.skill`
<!-- package-list:end -->

## Active skills by path

### root (43)
- `academic-paper-to-chinese-insight-pdf`
- `agent-skills-frontmatter-compatibility`
- `agent-skills-repo-publishing`
- `andrej-karpathy-perspective`
- `claude-code-litellm-gateway`
- `litellm-vertex-gemini-local-gateway`
- `chinese-pdf-report`
- `chinese-video-transcribe-pdf`
- `consulting-pdf-from-youtube`
- `dogfood`
- `elon-musk-perspective`
- `feishu-approval-fallback`
- `feishu-websocket-stability`
- `feynman-perspective`
- `find-skills`
- `github-auth-recovery`
- `huashu-design`
- `huashu-nuwa`
- `humanizer-zh`
- `ilya-sutskever-perspective`
- `litellm-vertex-proxy-repair`
- `macos-disk-cleanup`
- `london-reception-admissions` — [中文介绍](london-reception-admissions/README.zh-CN.md) / [English](london-reception-admissions/README.en.md)
- `mrbeast-perspective`
- `munger-perspective`
- `naval-perspective`
- `openclaw-feishu-bot-troubleshooting`
- `openclaw-litellm-gemini-gateway`
- `opencode-litellm-gemini-provider`
- `output-workspace-cleanup`
- `paul-graham-perspective`
- `precise-bilingual-subtitle`
- `steve-jobs-perspective`
- `steve-jobs-skill`
- `sun-yuchen-perspective`
- `sync-shared-skills-repo`
- `taleb-perspective`
- `trump-perspective`
- `video-bilingual-subtitle-delivery`
- `x-mastery-mentor`
- `youtube-bilingual-subtitle-delivery`
- `yuanbao`
- `zhang-yiming-perspective`
- `zhangxuefeng-perspective`

### apple (4)
- `apple/apple-notes`
- `apple/apple-reminders`
- `apple/findmy`
- `apple/imessage`

### autonomous-ai-agents (4)
- `autonomous-ai-agents/claude-code`
- `autonomous-ai-agents/codex`
- `autonomous-ai-agents/hermes-agent`
- `autonomous-ai-agents/opencode`

### creative (19)
- `creative/architecture-diagram`
- `creative/ascii-art`
- `creative/ascii-video`
- `creative/baoyu-comic`
- `creative/baoyu-infographic`
- `creative/claude-design`
- `creative/comfyui`
- `creative/creative-ideation`
- `creative/design-md`
- `creative/excalidraw`
- `creative/humanizer`
- `creative/manim-video`
- `creative/p5js`
- `creative/pixel-art`
- `creative/popular-web-designs`
- `creative/pretext`
- `creative/sketch`
- `creative/songwriting-and-ai-music`
- `creative/touchdesigner-mcp`

### curated (10)
- `curated/agent-platform-operations`
- `curated/agent-skill-lifecycle`
- `curated/automation-browser-api-workflows`
- `curated/chinese-pdf-document-workflows`
- `curated/communications-productivity-integrations`
- `curated/github-operations`
- `curated/local-media-smart-device-workflows`
- `curated/model-cli-and-review-workflows`
- `curated/video-transcription-subtitle-workflows`
- `curated/web-research-monitoring-workflows`

### data-science (1)
- `data-science/jupyter-live-kernel`

### devops (4)
- `devops/kanban-orchestrator`
- `devops/kanban-worker`
- `devops/output-workspace-cleanup`
- `devops/webhook-subscriptions`

### email (1)
- `email/himalaya`

### gaming (2)
- `gaming/minecraft-modpack-server`
- `gaming/pokemon-player`

### github (6)
- `github/codebase-inspection`
- `github/github-auth`
- `github/github-code-review`
- `github/github-issues`
- `github/github-pr-workflow`
- `github/github-repo-management`

### huashu-nuwa (15)
- `huashu-nuwa/examples/andrej-karpathy-perspective`
- `huashu-nuwa/examples/elon-musk-perspective`
- `huashu-nuwa/examples/feynman-perspective`
- `huashu-nuwa/examples/ilya-sutskever-perspective`
- `huashu-nuwa/examples/mrbeast-perspective`
- `huashu-nuwa/examples/munger-perspective`
- `huashu-nuwa/examples/naval-perspective`
- `huashu-nuwa/examples/paul-graham-perspective`
- `huashu-nuwa/examples/steve-jobs-perspective`
- `huashu-nuwa/examples/sun-yuchen-perspective`
- `huashu-nuwa/examples/taleb-perspective`
- `huashu-nuwa/examples/trump-perspective`
- `huashu-nuwa/examples/x-mastery-mentor`
- `huashu-nuwa/examples/zhang-yiming-perspective`
- `huashu-nuwa/examples/zhangxuefeng-perspective`

### mcp (1)
- `mcp/native-mcp`

### media (5)
- `media/gif-search`
- `media/heartmula`
- `media/songsee`
- `media/spotify`
- `media/youtube-content`

### mlops (13)
- `mlops/evaluation/lm-evaluation-harness`
- `mlops/evaluation/weights-and-biases`
- `mlops/huggingface-hub`
- `mlops/inference/llama-cpp`
- `mlops/inference/obliteratus`
- `mlops/inference/outlines`
- `mlops/inference/vllm`
- `mlops/models/audiocraft`
- `mlops/models/segment-anything`
- `mlops/research/dspy`
- `mlops/training/axolotl`
- `mlops/training/trl-fine-tuning`
- `mlops/training/unsloth`

### note-taking (1)
- `note-taking/obsidian`

### openclaw-imports (76)
- `openclaw-imports/1password`
- `openclaw-imports/agent-browser`
- `openclaw-imports/api-learner`
- `openclaw-imports/apple-notes`
- `openclaw-imports/apple-reminders`
- `openclaw-imports/auto-updater`
- `openclaw-imports/bear-notes`
- `openclaw-imports/blucli`
- `openclaw-imports/bluebubbles`
- `openclaw-imports/brave-search`
- `openclaw-imports/caldav-calendar`
- `openclaw-imports/camsnap`
- `openclaw-imports/canvas`
- `openclaw-imports/clawddocs`
- `openclaw-imports/clawhub`
- `openclaw-imports/clawk`
- `openclaw-imports/coding-agent`
- `openclaw-imports/discord`
- `openclaw-imports/eightctl`
- `openclaw-imports/gemini`
- `openclaw-imports/gh-issues`
- `openclaw-imports/gifgrep`
- `openclaw-imports/github`
- `openclaw-imports/gmail`
- `openclaw-imports/gog`
- `openclaw-imports/goplaces`
- `openclaw-imports/healthcheck`
- `openclaw-imports/himalaya`
- `openclaw-imports/imsg`
- `openclaw-imports/local-places`
- `openclaw-imports/markdown-converter`
- `openclaw-imports/mcporter`
- `openclaw-imports/model-usage`
- `openclaw-imports/multi-search-engine`
- `openclaw-imports/nano-banana-pro`
- `openclaw-imports/nano-pdf`
- `openclaw-imports/node-connect`
- `openclaw-imports/notion`
- `openclaw-imports/obsidian`
- `openclaw-imports/ontology`
- `openclaw-imports/openai-image-gen`
- `openclaw-imports/openai-whisper`
- `openclaw-imports/openai-whisper-api`
- `openclaw-imports/openclaw-backup`
- `openclaw-imports/openclaw-browser-auto`
- `openclaw-imports/openclaw-cheatsheet`
- `openclaw-imports/openclaw-cost-auditor`
- `openclaw-imports/openclaw-memory-docs`
- `openclaw-imports/openclaw-shield`
- `openclaw-imports/openhue`
- `openclaw-imports/oracle`
- `openclaw-imports/ordercli`
- `openclaw-imports/peekaboo`
- `openclaw-imports/proactive-agent`
- `openclaw-imports/qmd`
- `openclaw-imports/sag`
- `openclaw-imports/self-improving-agent`
- `openclaw-imports/session-logs`
- `openclaw-imports/sherpa-onnx-tts`
- `openclaw-imports/skill-creator`
- `openclaw-imports/skill-pdf-content-extractor`
- `openclaw-imports/slack`
- `openclaw-imports/sonoscli`
- `openclaw-imports/spotify-player`
- `openclaw-imports/summarize`
- `openclaw-imports/taskflow`
- `openclaw-imports/taskflow-inbox-triage`
- `openclaw-imports/tavily-search`
- `openclaw-imports/things-mac`
- `openclaw-imports/tmux`
- `openclaw-imports/trello`
- `openclaw-imports/video-frames`
- `openclaw-imports/voice-call`
- `openclaw-imports/wacli`
- `openclaw-imports/weather`
- `openclaw-imports/youtube-watcher`

### productivity (8)
- `productivity/airtable`
- `productivity/google-workspace`
- `productivity/linear`
- `productivity/maps`
- `productivity/nano-pdf`
- `productivity/notion`
- `productivity/ocr-and-documents`
- `productivity/powerpoint`

### red-teaming (1)
- `red-teaming/godmode`

### research (5)
- `research/arxiv`
- `research/blogwatcher`
- `research/llm-wiki`
- `research/polymarket`
- `research/research-paper-writing`

### smart-home (1)
- `smart-home/openhue`

### social-media (1)
- `social-media/xurl`

### software-development (11)
- `software-development/debugging-hermes-tui-commands`
- `software-development/hermes-agent-skill-authoring`
- `software-development/node-inspect-debugger`
- `software-development/plan`
- `software-development/python-debugpy`
- `software-development/requesting-code-review`
- `software-development/spike`
- `software-development/subagent-driven-development`
- `software-development/systematic-debugging`
- `software-development/test-driven-development`
- `software-development/writing-plans`

### user-imports (2)
- `user-imports/chinese-asr-transcript-polishing`
- `user-imports/output-workspace-cleanup`

## Active skill leaf names

- `1password`
- `academic-paper-to-chinese-insight-pdf`
- `agent-browser`
- `agent-platform-operations`
- `agent-skill-lifecycle`
- `agent-skills-repo-publishing`
- `airtable`
- `andrej-karpathy-perspective`
- `api-learner`
- `apple-notes`
- `apple-reminders`
- `architecture-diagram`
- `arxiv`
- `ascii-art`
- `ascii-video`
- `audiocraft`
- `auto-updater`
- `automation-browser-api-workflows`
- `axolotl`
- `baoyu-comic`
- `baoyu-infographic`
- `bear-notes`
- `blogwatcher`
- `blucli`
- `bluebubbles`
- `brave-search`
- `caldav-calendar`
- `camsnap`
- `canvas`
- `chinese-asr-transcript-polishing`
- `chinese-pdf-document-workflows`
- `chinese-pdf-report`
- `chinese-video-transcribe-pdf`
- `claude-code`
- `claude-design`
- `claude-code-litellm-gateway`
- `clawddocs`
- `clawhub`
- `clawk`
- `codebase-inspection`
- `codex`
- `coding-agent`
- `comfyui`
- `communications-productivity-integrations`
- `consulting-pdf-from-youtube`
- `creative-ideation`
- `debugging-hermes-tui-commands`
- `design-md`
- `discord`
- `dogfood`
- `dspy`
- `eightctl`
- `elon-musk-perspective`
- `excalidraw`
- `feishu-approval-fallback`
- `feishu-websocket-stability`
- `feynman-perspective`
- `find-skills`
- `findmy`
- `gemini`
- `gh-issues`
- `gif-search`
- `gifgrep`
- `github`
- `github-auth`
- `github-auth-recovery`
- `github-code-review`
- `github-issues`
- `github-operations`
- `github-pr-workflow`
- `github-repo-management`
- `gmail`
- `godmode`
- `gog`
- `google-workspace`
- `goplaces`
- `healthcheck`
- `heartmula`
- `hermes-agent`
- `hermes-agent-skill-authoring`
- `himalaya`
- `huashu-design`
- `huashu-nuwa`
- `huggingface-hub`
- `humanizer`
- `humanizer-zh`
- `ilya-sutskever-perspective`
- `imessage`
- `imsg`
- `jupyter-live-kernel`
- `kanban-orchestrator`
- `kanban-worker`
- `linear`
- `litellm-vertex-proxy-repair`
- `llama-cpp`
- `llm-wiki`
- `lm-evaluation-harness`
- `local-media-smart-device-workflows`
- `local-places`
- `macos-disk-cleanup`
- `london-reception-admissions`
- `manim-video`
- `maps`
- `markdown-converter`
- `mcporter`
- `minecraft-modpack-server`
- `model-cli-and-review-workflows`
- `model-usage`
- `mrbeast-perspective`
- `multi-search-engine`
- `munger-perspective`
- `nano-banana-pro`
- `nano-pdf`
- `native-mcp`
- `naval-perspective`
- `node-connect`
- `node-inspect-debugger`
- `notion`
- `obliteratus`
- `obsidian`
- `ocr-and-documents`
- `ontology`
- `openai-image-gen`
- `openai-whisper`
- `openai-whisper-api`
- `openclaw-backup`
- `openclaw-browser-auto`
- `openclaw-cheatsheet`
- `openclaw-cost-auditor`
- `openclaw-feishu-bot-troubleshooting`
- `openclaw-memory-docs`
- `openclaw-shield`
- `opencode`
- `openhue`
- `oracle`
- `ordercli`
- `outlines`
- `output-workspace-cleanup`
- `p5js`
- `paul-graham-perspective`
- `peekaboo`
- `pixel-art`
- `plan`
- `pokemon-player`
- `polymarket`
- `popular-web-designs`
- `powerpoint`
- `precise-bilingual-subtitle`
- `pretext`
- `proactive-agent`
- `python-debugpy`
- `qmd`
- `requesting-code-review`
- `research-paper-writing`
- `sag`
- `segment-anything`
- `self-improving-agent`
- `session-logs`
- `sherpa-onnx-tts`
- `sketch`
- `skill-creator`
- `skill-pdf-content-extractor`
- `slack`
- `songsee`
- `songwriting-and-ai-music`
- `sonoscli`
- `spike`
- `spotify`
- `spotify-player`
- `steve-jobs-perspective`
- `steve-jobs-skill`
- `subagent-driven-development`
- `summarize`
- `sun-yuchen-perspective`
- `sync-shared-skills-repo`
- `systematic-debugging`
- `taleb-perspective`
- `taskflow`
- `taskflow-inbox-triage`
- `tavily-search`
- `test-driven-development`
- `things-mac`
- `tmux`
- `touchdesigner-mcp`
- `trello`
- `trl-fine-tuning`
- `trump-perspective`
- `unsloth`
- `video-bilingual-subtitle-delivery`
- `video-frames`
- `video-transcription-subtitle-workflows`
- `vllm`
- `voice-call`
- `wacli`
- `weather`
- `web-research-monitoring-workflows`
- `webhook-subscriptions`
- `weights-and-biases`
- `writing-plans`
- `x-mastery-mentor`
- `xurl`
- `youtube-bilingual-subtitle-delivery`
- `youtube-content`
- `youtube-watcher`
- `yuanbao`
- `zhang-yiming-perspective`
- `zhangxuefeng-perspective`

## Contribution note

Keep each skill folder focused. Prefer one `SKILL.md`, reusable logic in `scripts/`, supporting details in `references/`, and example assets only when they materially improve reuse.
