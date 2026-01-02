# Repository Guidelines

Use this repo to convert NotebookLM assets into YouTube-ready deliverables (infographic, audio, MP4, and post text).

## Project Structure & Module Organization

- `common/`: shared assets (`logo.png`) and the YouTube description template (`template.md`).
- `posts/YYYYMMDD/notebook-lm-src/`: raw NotebookLM exports (`notebook-lm-info.md`, `*.m4a`, source images).
- `posts/YYYYMMDD/youtube-target/`: generated outputs (`infographic.png`, `audio.m4a`, `video.mp4`, `youtube-post.md`).
- `scripts/`: automation for logo overlay and MP4 rendering.
- `work-logs/`: submodule for project logs.

## Build, Test, and Development Commands

Create a local virtualenv and install dependencies:

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
```

Key scripts:

```bash
python scripts/overlay_logo.py --base posts/20260102/notebook-lm-src/unnamed.png --logo common/logo.png --out posts/20260102/youtube-target/infographic.png
python scripts/render_mp4.py --image posts/20260102/youtube-target/infographic.png --audio posts/20260102/youtube-target/audio.m4a --out posts/20260102/youtube-target/video.mp4
```

## Coding Style & Naming Conventions

- Python: 4 spaces, `snake_case`, small focused scripts.
- Outputs use `infographic.png`, `audio.m4a`, `video.mp4`, `youtube-post.md`.

## Testing Guidelines

No automated tests yet. If you add tests, place them under `tests/` and document the command here.

## Commit & Pull Request Guidelines

Use Conventional Commits (for example, `feat: add mp4 render script`, `docs: update readme`).

Pull requests should include:

- A concise description and validation steps.
- Screenshots for infographic or UI changes.

## Security & Configuration Tips

- Do not commit secrets; use `.env` only when needed and add it to `.gitignore`.
- `imageio-ffmpeg` downloads an FFmpeg binary on first run; document network requirements if needed.

## Agent-Specific Instructions

- Update this file whenever scripts, dependencies, or required workflows change.
