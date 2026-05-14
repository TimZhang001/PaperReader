# DMS Paper Reader

This repository is a Driver Monitoring System (DMS) research workspace. It keeps paper PDFs, reading notes, repo reproduction records, datasets, and experiment outputs separated so literature review and code testing can evolve without mixing artifacts.

## Directory Map

```text
literature/       Papers, reading notes, surveys, and topic indexes
experiments/      Local runnable demos, baselines, and prototypes
external-repos/   Evaluation notes for third-party repositories
datasets/         Local raw/processed data and annotations, ignored by git
results/          Figures, logs, metrics, and generated outputs, ignored by git
docs/             Repository structure, taxonomy, and workflow docs
templates/        Reusable note and reproduction templates
```

## Current Entry Points

- Paper archive: `literature/papers/2025/`, `literature/papers/2026/`
- Topic index: `literature/topic-index.md`
- Survey note: `literature/surveys/driver_safety_monitoring_survey.md`
- MediaPipe pose demo: `experiments/mediapipe_pose/mediapipe_pose_demo.py`

## Basic Commands

```bash
python -m pip install mediapipe opencv-python numpy
python -m py_compile experiments/mediapipe_pose/mediapipe_pose_demo.py
python experiments/mediapipe_pose/mediapipe_pose_demo.py --input /path/to/image.jpg --output /tmp/pose.jpg --json-output /tmp/pose.json
```

Keep source papers and notes tracked. Keep datasets, cloned repos, downloaded models, and generated results out of git unless they are small, curated, and intentionally documented.
