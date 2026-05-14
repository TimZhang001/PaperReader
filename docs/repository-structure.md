# Repository Structure

## Design Principles

1. Keep paper assets stable: PDFs and Markdown notes live together under `literature/papers/YYYY/`.
2. Separate evidence from execution: literature notes, third-party repo evaluations, local experiments, datasets, and results each have their own top-level area.
3. Track knowledge, not bulky artifacts: commit summaries, configs, templates, and small scripts; ignore raw data, cloned repos, model downloads, and generated outputs.

## Folder Roles

| Path | Purpose |
| --- | --- |
| `literature/papers/YYYY/` | Source PDFs and paired reading notes by publication year. |
| `literature/surveys/` | Long-form synthesis, survey notes, and research questions. |
| `experiments/` | Self-contained runnable demos or baselines owned by this repo. |
| `external-repos/` | One Markdown evaluation note per third-party repo tested locally. |
| `datasets/` | Local data staging: `raw/`, `processed/`, `annotations/`. |
| `results/` | Local experiment outputs: figures, logs, metrics, and reports. |
| `templates/` | Reusable paper-note and repo-evaluation templates. |

## Naming Rules

- Paper files: keep paired names, for example `14_DHECA-SuperGaze双头眼交叉注意力视线估计.pdf` and `.md`.
- Repo evaluations: use `external-repos/<repo-name>.md`.
- Experiments: use lowercase snake case or concise domain names, for example `experiments/mediapipe_pose/`.
- Results: write outputs under `results/<experiment-name>/` or `results/figures/`.
