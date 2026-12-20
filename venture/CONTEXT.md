# Sylva venture - the pipeline

The flow in one line: say what must be true, find evidence, put the evidence into the numbers, pitch from the numbers.

| Stage | Job |
|---|---|
| `01_assumptions` | one file per assumption, with status |
| `02_research` | sourced evidence for each assumption |
| `03_model` | the financial model spreadsheet |
| `04_pitch` | pilot deck and proposal |

Each stage's own `CONTEXT.md` holds its inputs, outputs and check.

Factory (stable): `_shared/sylva-brief.md` (what Sylva is and the commitments every output must respect), `_templates/` (blank starters).
Product (changes with each round of work): the assumption files in `01_assumptions/` and each later stage's `output/`.

Status is what exists: an assumption's state is the `status:` line in its own file; a research stream is done when its file is in `02_research/output/` and its `check.md` says pass.

Not built yet, on purpose: a `05_pilot/` record library (one folder per pilot farm, with interview notes). Create it when the first farm conversation happens.
