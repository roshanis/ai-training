# Course and slides build source

Everything in this repository is generated from one source of truth: [`course.py`](course.py).

## Rebuild all Markdown docs and lecture PDFs

From the repository root:

```sh
python3 slides-source/build_course.py
```

This checks consistency (every Explain-it concept and guide link), regenerates all Markdown files (`README.md`, `syllabus.md`, `schedule.md`, `resources.md`, `explain-it-checklist.md`, `lectures/*/README.md`, `psets/*.md`, `final-project/README.md`, and `claude-project/01..05`), writes `slides-source/weeks.json`, and renders all 9 lecture slide PDFs (Optional Week 0 + Weeks 1 to 8) via headless Google Chrome / Chromium.

To regenerate only the Markdown files and `weeks.json` without rendering PDFs:

```sh
python3 slides-source/build_course.py --no-pdf
```

## Optional: build editable PowerPoint (`.pptx`) decks

```sh
cd slides-source
npm install
node build_decks.js dist
```

The slides use the Inter font (falling back to the system sans-serif font when Inter is not installed).
