# Repository Guidelines

## Project Structure & Module Organization

This repository is organized as a DMS research workspace for paper reading, repo reproduction, and experiment tracking.

- `literature/papers/YYYY/` stores paper PDFs and Markdown summaries by year.
- `literature/surveys/` stores cross-paper surveys and synthesis notes.
- `experiments/` contains runnable demos and local validation code.
- `external-repos/` documents third-party repo evaluations; cloned repos stay ignored.
- `datasets/` and `results/` are local workspaces for data and experiment outputs.

Keep each paper’s PDF and Markdown note together, using matching numeric prefixes when possible, for example `01_主题.pdf` and `01_主题.md`.

## Build, Test, and Development Commands

There is no central build system yet. Use direct Python commands for code work:

```bash
python -m pip install mediapipe opencv-python numpy
python -m py_compile experiments/mediapipe_pose/mediapipe_pose_demo.py
python experiments/mediapipe_pose/mediapipe_pose_demo.py --input /path/to/image.jpg --output /tmp/pose.jpg --json-output /tmp/pose.json
```

`py_compile` checks Python syntax without running the demo. The demo command runs pose detection on an image and writes annotated output plus JSON results.

## Coding Style & Naming Conventions

Use Python 3 style with 4-space indentation, clear function names, and type hints for public helper functions. Prefer `pathlib.Path` for filesystem paths and `argparse` for command-line tools, matching the existing MediaPipe demo.

For papers, use concise filenames that preserve ordering and topic context: `NN_short-topic.md` or `A1_short-topic.pdf`. Markdown summaries should use descriptive headings and keep paper metadata near the top.

## Testing Guidelines

No formal test framework is configured. For Python changes, at minimum run:

```bash
python -m py_compile experiments/mediapipe_pose/mediapipe_pose_demo.py
```

When changing runtime behavior, also run the relevant script with a small local image or video and verify both visual output and JSON/JSONL output. If a test suite is added later, place tests under `tests/` and name files `test_<module>.py`.

## Commit & Pull Request Guidelines

The current `main` branch has no commit history, so no repository-specific commit convention exists yet. Use short, imperative commit subjects such as `Add MediaPipe pose demo notes` or `Update 2026 DMS paper summary`.

Pull requests should include a brief purpose statement, changed paths, validation commands run, and screenshots or output samples when code produces visual results. Link related issues or papers where applicable.

## Security & Configuration Tips

Do not commit large generated outputs, private datasets, credentials, or local camera captures. Downloaded models under `experiments/mediapipe_pose/models/` are ignored by default; document how to regenerate them.
