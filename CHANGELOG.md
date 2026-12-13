# Changelog

All notable changes to this repository should be documented in this file.

The format is inspired by Keep a Changelog, adapted for skill repositories where the shipped unit is a reusable skill folder plus its scripts, references, and optional packaged `.skill` artifact.

## [Unreleased]

### Added
- New skill: `skills/remote-mac-whisper/`
  - Transcribe authorized audio or video on an Apple Silicon Mac using Whisper over SSH. Check hardware and MPS, return an SRT with checksum and timeline validation, and clean up the remote job.
  - Added the operations guide, CLI, offline tests, and `packages/remote-mac-whisper.skill`.
- New skill: `skills/london-reception-admissions/`
  - London Reception preparation covering cross-borough routes, year-specific policies, CAF/SIF, clergy evidence, tour-transcript conflicts and submission receipts.
  - Added English/Chinese introductions, anonymised process lessons and an application brief template.
- New skill: `skills/macos-disk-cleanup/`
  - Added a read-only macOS disk scan and guarded cleanup for npm/pip download caches and explicitly authorized Ollama/LM Studio models.
  - Preserve work files, credentials, conversations, application settings, installed dependencies, and inference runtimes; write Markdown/JSON audit reports.
  - Added 10 temporary-directory safety tests and `packages/macos-disk-cleanup.skill`.
- New skill: `skills/humanizer-zh/`
  - Added a Chinese-first rewrite and editing workflow for removing formulaic AI-writing patterns while preserving meaning, audience, and authentic voice.
  - Adapted from `op7418/Humanizer-zh` under its MIT license; normalized frontmatter for this repository's package validator.
- New Lark CLI skill folders: `lark-apps`, `lark-note`, and `lark-vc-agent`.
- New skill: `skills/litellm-vertex-gemini-local-gateway/`
  - Added `SKILL.md`
  - Added `references/fresh-macos-runbook.md`
  - Added `references/config-templates.md`
  - Added `references/api_reference.md`
  - Added `references/claude-code-integration.md`
  - Added `references/openclaw-integration.md`
  - Added `references/troubleshooting.md`
  - Added `scripts/render_gateway_bundle.py`
  - Added `scripts/claude-gemini-wrapper.sh`
  - Added `scripts/claude-direct-wrapper.sh`
  - Added `scripts/claude-sonnet-direct-wrapper.sh`
- New skill: `skills/openclaw-litellm-gemini-gateway/`
  - Added `SKILL.md`
  - Added `references/config-snippets.md`
  - Added `references/verification-and-rollback.md`
- New packaged artifacts:
  - `packages/litellm-vertex-gemini-local-gateway.skill`
  - `packages/openclaw-litellm-gemini-gateway.skill`
- New skill: `skills/agent-skills-frontmatter-compatibility/`
  - Added `SKILL.md`
  - Added `references/examples.md`
- New packaged artifact:
  - `packages/agent-skills-frontmatter-compatibility.skill`
- Documented Toby's local sync wrapper command `skills-sync` in `SYNC.md`.

### Changed
- `remote-mac-whisper` now ships complete English and Simplified Chinese instructions and an operations guide, with the original scripts unchanged.
- New or substantively updated skills require both languages; changed-skill CI leaves untouched legacy skills alone.
- Refreshed the published Lark CLI skill snapshot from the current local `lark-cli` 1.0.72 skill library, including expanded reference coverage and updated safety/authentication guidance.
- Updated `README.md` and `skills/README.md` so the new LiteLLM/OpenClaw gateway skills are discoverable from both the quick-pick section and the catalog.
- Hardened `opencode-litellm-gemini-provider` with setup/verify scripts that avoid wrapper mode, use config-file secret references, back up existing OpenCode config, and support both `~/TobyLab` and `~/GitHub-Codebase` LiteLLM checkout layouts.
- Updated `SYNC.md` to record the current frontmatter-compatibility repair playbook for fragile SKILL packaging failures.
- Added explicit repo docs for the preferred metadata-only fixes: remove `version:`, rewrite `description:` as a plain one-line string, avoid YAML block scalars, and rerun a full rebuild after the fix.
- Added unit tests for sync/check behavior in `tests/test_sync_package_lists.py`.
- Added `--check-only` mode to `scripts/sync_package_lists.py` so maintainers can detect package-list drift without rewriting files.

## [2026-04-24] - Skill catalog, packaging, and CI refresh

### Summary
This update expands the repository from a subtitle/PDF-focused collection into a more coherent multi-skill catalog covering video subtitle delivery, Chinese PDF generation, academic-paper insight reporting, and YouTube-to-consulting-report workflows. It also improves README navigation, adds package-list consistency checks, adds a rebuild helper for maintainers, surfaces repository popularity with Star History in the README, and now includes a dedicated package-list sync helper.

### Added
- New skill: `skills/consulting-pdf-from-youtube/`
  - Added `SKILL.md`
  - Added `references/output-package.md`
  - Added `references/style-variants.md`
- New packaged artifacts:
  - `packages/consulting-pdf-from-youtube.skill`
  - `packages/academic-paper-to-chinese-insight-pdf.skill`
- New directory index:
  - `skills/README.md`
- New repository changelog:
  - `CHANGELOG.md`
- New validation and release automation:
  - `.github/workflows/validate-skills-repo.yml`
  - `.github/workflows/release-skill-packages.yml`
  - `scripts/validate_skills_repo.py`
  - `scripts/rebuild_all_packages.py`
  - `scripts/sync_package_lists.py`

### Changed
- Refreshed `README.md` to:
  - include a clearer skill catalog table
  - standardize featured skill presentation
  - include all current skills in a more consistent order and format
  - update repository structure and packaged-artifact listings
  - add a quick “Choose the right skill” decision section
  - add badges for validation, releases, latest release, and license
  - embed a Star History chart to make repo traction visible and encourage stars/contributions
- Updated `CONTRIBUTING.md` to:
  - recognize optional `assets/` folders when examples materially improve reuse
  - require explicit verification/quality checks when output quality matters
- Added package freshness validation to CI so `.skill` artifacts must stay in sync with source skill folders
- Added package-list consistency validation so documented package lists cannot drift from the real `packages/` directory
- Added a dedicated sync helper so maintainers can automatically rewrite package-list blocks instead of editing them by hand

### Why this matters
- Makes the repo easier to scan for both humans and agents
- Documents a reusable workflow for turning YouTube videos into premium report deliverables
- Keeps packaged `.skill` distribution in sync with source skill folders
- Raises the quality bar from “workflow exists” to “workflow plus validation standard exists”
- Prevents stale package artifacts from silently drifting away from source skills
- Adds a one-step GitHub Release path for publishing all packaged skills as release assets
- Makes the repository’s popularity visible on the README so users can judge traction and are nudged to star/contribute

### PR-style notes
**Problem solved**
- The repo lacked a reusable skill for YouTube-to-premium-report delivery.
- Packaged artifacts were incomplete relative to the available source skills.
- README featured skills and catalog formatting had drifted into inconsistent ordering and presentation.

**What was added**
- A new skill for transcript-first, premium PDF reporting from YouTube videos
- A packaged `.skill` artifact for that workflow
- A skills index and changelog to improve repository navigation and maintenance

**What was standardized**
- Featured skills section formatting
- Skill ordering and repo structure presentation
- Contribution guidance around verification and example assets

**Follow-up ideas**
- Add release notes conventions for major skill-catalog updates
- Add optional schema validation for YAML frontmatter fields
- Add a package rebuild helper command for contributors
