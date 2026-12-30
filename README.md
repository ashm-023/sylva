# Sylva

**Helping farms switch to regenerative farming, and helping companies learn from how nature solves problems.**

Regenerative farming, conservation, AI search · Co-founded by Aarrush Gupta and Aditya Sharma · June 2026 to now

## The idea

Regenerative farming rebuilds the soil instead of wearing it out. Switching to it is hard for a farmer. Which trees and crops suit this land? What gets planted first? Who pays for it? And how do you know the soil is getting better?

We started Sylva to help with all four: a planting plan for the farm, help with the EU money that pays farmers to switch, and a cheap sensor that measures the soil.

There's a second side to it, called **Sylva-wild**. Nature gets a lot done with very little waste, and engineers can learn from that (it's called biomimicry). A company describes its problem, and Sylva-wild searches research on how nature solves it. In return, the company can donate to a group that protects the habitat the answer came from.

## What we did

- Created an agroforestry database of 611 species, and a tool that uses it to draft a farm's planting plan from its coordinates
- Built an AI search of 99,309 research records that shows companies how nature solves their problem
- Wrote the regenerative farming plan and worked out whether subsidy consulting could pay for it
- Designed a low-cost solar soil sensor, now being built

Aarrush made the species database, the nature search and the business research. Aditya made the first soil sensor. We built the farm planner and the website together.

## Where it stands

| Part | Status |
|---|---|
| Planting plans | **Working prototype.** Runs on your own computer |
| Sylva-wild | **Working prototype.** Runs on your own computer. We have no deal with any nature reserve |
| Subsidy consulting | **Stopped in December 2026.** A 50 hectare farm would have paid us about 1,110 euros a year and cost about 1,200 euros to serve |
| Soil sensor | **Being built.** The first version is in this repo. The new solar one isn't here yet |

We published everything, including what didn't work, for anyone who is thinking about a similar business or wants to reuse the parts.

## What is here

| Part | What it is | Where |
|---|---|---|
| Subsidy consulting playbook | Eleven assumptions the business depends on, the evidence for each, a financial model, a pilot proposal and a farmer interview script | [venture/](venture/FINDINGS.md) |
| Data and software | An API that profiles a farm from open data (soil, terrain, vegetation, biodiversity), ranks suitable tree and crop species, and writes a phased transition plan; a React site on top | `app/`, `frontend/`, `data/` |
| Hardware | An ESP32 soil node (moisture, temperature, optional conductivity) that stores readings offline and uploads them when it has a connection; about $25 to $45 in parts | [hardware/esp32/](hardware/esp32/README.md) |
| Sylva-wild and its open data | The search above, plus the library, industry map and 99,309-record catalogue behind it | `app/services/wild/`, `data/nature/`, [RUNNING.md](RUNNING.md#sylva-wild) |

## What we found about subsidy consulting

Full version with sources: [venture/FINDINGS.md](venture/FINDINGS.md).

The research covered Spain first (olive groves and vineyards), then the wider EU and the UK. Of the eleven assumptions, one was refuted, eight were weakened and two are still untested.

1. **Most of the money is already claimed.** In 2024 the plant-cover payment for tree crops went to 223,672 farmers on 2.25 million hectares, and 79% of applicants already claim an eco-regime. A consultant cannot charge a share of money the farmer already receives.
2. **Filing is close to free.** Banks, co-operatives and farm unions file the yearly application for 0 to 10 euros, or about 0.6% of the subsidy. A 20% fee cannot be sold as help with paperwork.
3. **The fee is too small on a typical farm.** At a 20% cap, a 50 hectare olive grove on medium slopes yields about 1,110 euros a year, against an estimated 1,200 euros to serve it. Break-even is near 55 hectares, and the average claimant enrols about 10.
4. **Nobody was found who pays for the sensor's data.** Carbon schemes require laboratory samples or validated models, which a low-cost moisture node does not provide. The only direct buyer of moisture readings is a farmer who irrigates.
5. **Where land is still tilled, the likely reason is cost, not paperwork.** The ministry's own costing of establishing ground cover on bare soil is higher than the payment for it. No measured effect of ground cover on rainfed olive or vine yields in Spain was found, so the farmer's risk is unquantified. Why these farmers have not joined was not established.
6. **The UK is not a near-term market.** England's main scheme closed without notice in 2025 and its 2026 window lasted six hours. EU payments after 2027 are likely to continue but at rates nobody can yet confirm.

### What we would do instead

- Charge only on subsidy the farm does not already receive, and screen farms for that before any visit.
- Sell through co-operatives, which already hold the farmer relationship, and not farm by farm.
- Use the sensor on an open agronomy question: does ground cover take water from the trees? Measure soil moisture under cover and under bare soil on the same farm.
- Talk to ten to fifteen farmers before building anything further. We did not, and it is the largest gap in this work.

## How far to trust this

- The findings are desk research from public sources, done with AI research agents and then fact-checked against the sources. Eight of nine research streams passed a second, independent check. The Spanish payment rates stream did not get its second check.
- No farmer or co-operative was interviewed. Willingness to pay is untested.
- The cost of serving a farm is an estimate. The payment rates are 2026 provisional figures.
- The software and the sensor node are prototypes. The node has not run a season in a field.

## Run it

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows; on Mac or Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload   # API docs at http://localhost:8000/docs
```

The farm plan works without any API key. Endpoints, the web UI, deployment and the nature data are covered in [RUNNING.md](RUNNING.md). The sensor firmware and parts list are in [hardware/esp32/](hardware/esp32/README.md).

## Repository map

```
venture/      the business case: assumptions, research, model, pitch (start at FINDINGS.md)
app/          FastAPI backend: farm profile, species match, transition plan, sensor ingest
frontend/     React (Vite) site
hardware/     ESP32 soil node firmware and parts list
data/         species database and open nature data
scripts/      data builders
tests/        backend tests
docs/         build plans and the soil node technical note
```

[AGENTS.md](AGENTS.md) maps the repository in more detail.

## Reuse

The nature data is published under CC BY 4.0; see [RUNNING.md](RUNNING.md) for the attribution line. A licence for the code and the venture documents has not been chosen yet.
