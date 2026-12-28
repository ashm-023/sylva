# Sylva: what we would do in regenerative farming subsidy consulting

Regenerative farming rebuilds the soil, and the EU already pays farmers to do it. We thought many farms were missing out on that money, and we wanted to help them get it.

**We were wrong about the money.** Most of it is already claimed. On a 50 hectare farm we would have earned about 1,110 euros a year, against an estimated 1,200 euros to serve it. So we stopped in December 2026.

Sylva was a student venture to help farms switch to regenerative farming. The plan had three parts: work out the best-paying subsidy strategy for a farm and take a capped share of it, give the farmer a planting and transition plan from open soil and climate data, and prove the change in the soil with a low-cost sensor node.

We built working software and a hardware prototype, then tested the business model against evidence before pitching it to a first farm. The evidence did not support the model as designed, so we published everything: the playbook, the research, the financial model, the code and the hardware design. We did not interview any farmers, and the software and the sensor are still prototypes (see [How far to trust this](#how-far-to-trust-this)).

This repository is for anyone considering a similar business, and for anyone who wants to reuse the parts.

## Sylva-wild: borrowing nature's designs

Nature gets a lot done with very little waste, and engineers can learn from that (it's called biomimicry). Sylva-wild was our idea for a fair swap: companies donate to nature reserves to help protect them, and in return they get the research they need to design their own tools the way nature would.

- **Built:** a company describes its problem, and Sylva-wild searches 99,309 research records for how nature solves it. Where it can, it links to a group that protects that habitat, so the company can donate.
- **Not built:** working with the reserves directly. That was still a plan when we stopped.

How to run it: [RUNNING.md](RUNNING.md#sylva-wild).

## What is here

| Part | What it is | Where |
|---|---|---|
| Subsidy consulting playbook | Eleven assumptions the business depends on, the evidence for each, a financial model, a pilot proposal and a farmer interview script | [venture/](venture/FINDINGS.md) |
| Data and software | An API that profiles a farm from open data (soil, terrain, vegetation, biodiversity), ranks suitable tree and crop species, and writes a phased transition plan; a React site on top | `app/`, `frontend/`, `data/` |
| Hardware | An ESP32 soil node (moisture, temperature, optional conductivity) that stores readings offline and uploads them when it has a connection; about $25 to $45 in parts | [hardware/esp32/](hardware/esp32/README.md) |
| Sylva-wild and its open data | The search above, plus the library, industry map and 99,309-record catalogue behind it | `app/services/wild/`, `data/nature/`, [RUNNING.md](RUNNING.md#sylva-wild) |

## What we found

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
