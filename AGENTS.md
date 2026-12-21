# Sylva

Sylva was a venture to help farms switch to regenerative farming: work out the best-paying subsidy strategy for a farm, take a capped share of that subsidy, and build a soil-health data layer with a sensor node. The venture stopped in December 2026 after research did not support the model; the verdict is in [venture/FINDINGS.md](venture/FINDINGS.md). This repo is now an open record: the product code, the hardware design and the venture work (assumptions, research, model, pitch).

## Where things live

| Folder | What it holds |
|---|---|
| `venture/` | the business pipeline: assumptions, research, financial model, pitch. Start at [venture/CONTEXT.md](venture/CONTEXT.md) |
| `app/` | FastAPI backend: routers for farm, match, recommendations, sensors, nature and wild; services behind them |
| `frontend/` | React (Vite) site: farm plan, Nature, Sylva-wild and Hardware pages |
| `hardware/esp32/` | soil node firmware and parts list |
| `data/` | `species_db.json` and `data/nature/` (nature library, catalogue, Sylva-wild index) |
| `scripts/` | data builders: species ingestion and the `scripts/nature/` harvest, index and review tools |
| `agroforestree_data/` | sources the species database was built from |
| `tests/` | backend tests, by area: `farm/`, `nature/`, `wild/` |
| `docs/` | build plans and the soil node preprint |
| `connected-systems/` | a separate research report; not part of the product or the venture pipeline |
| `api/` | the Vercel entry point |
| `_archive/` | finished or superseded files that current work does not read; kept, never deleted |

Code folders stay at the root on purpose: imports, run commands and the deploy files (`Dockerfile`, `render.yaml`, `vercel.json`) point at them. [README.md](README.md) is the public overview; [RUNNING.md](RUNNING.md) covers running, endpoints and deployment; the live site deploys from a different GitHub repository, so merging here does not deploy.

## Route by task

| If the task is | Go to | Then stop at |
|---|---|---|
| stating or re-ranking what must be true for Sylva to work | [01_assumptions](venture/01_assumptions/CONTEXT.md) | its check |
| gathering evidence on an assumption | [02_research](venture/02_research/CONTEXT.md) | its check |
| changing a number (rate, fee, cost) | [03_model](venture/03_model/CONTEXT.md) | its check |
| changing the deck or pilot proposal | [04_pitch](venture/04_pitch/CONTEXT.md) | its check |
| asked for venture status | read the `status:` line of each file in `venture/01_assumptions/`, then the first line of each `check.md` in `venture/02_research/output/` | report it |
| changing the API | `app/` and the matching folder under `tests/` | `python -m pytest tests` passes |
| changing the site | `frontend/src/` | `npm run build` in `frontend/` succeeds |

## The one rule

Numbers flow one way: research changes the model, the model changes the pitch. Never edit a figure in the deck that the model does not already carry.
