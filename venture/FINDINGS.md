# Findings: does subsidy consulting for regenerative farming work as a business?

**Short answer: not as we designed it.** This page gives the verdict on each assumption and links to the evidence. It was written in December 2026, when the venture stopped.

## The model we tested

- **Layer 1, subsidy consulting.** Screen a farm, work out the best-paying mix of regenerative practices and payments, and charge a share of the subsidy, capped at 20%.
- **Layer 2, soil data.** Install a low-cost sensor node, give the farm a soil record, and later sell that data to carbon schemes, food buyers or lenders.
- **Working example.** A 50 hectare rainfed olive grove in Jaén, Spain.

The full brief is in [_shared/sylva-brief.md](_shared/sylva-brief.md).

## Verdict by assumption

Each assumption file states what we assumed, what breaks if it is false, and what the research found.

| # | Assumption | Status | What the evidence says |
|---|---|---|---|
| [a01](01_assumptions/a01-fee-legality.md) | A fee that is a share of the subsidy is legal | untested | No rule against it was found if the farmer is paid first and then invoiced. A Spanish agricultural lawyer has not confirmed this. |
| [a02](01_assumptions/a02-funding-durability-eu.md) | EU money for regenerative practices lasts | weakened | Payments are likely to continue after 2027, but no rates are confirmed beyond that year. |
| [a03](01_assumptions/a03-funding-durability-uk.md) | UK schemes are stable enough to enter later | refuted | False for England today: the main scheme closed without notice in 2025 and its 2026 window lasted six hours. |
| [a04](01_assumptions/a04-incumbents-leave-room.md) | Existing filers leave room for a consultant | weakened | Filing costs 0 to 10 euros through banks, co-operatives and unions. No one was found publishing farm-by-farm transition plans, but that is absence of evidence from websites. |
| [a05](01_assumptions/a05-farmers-will-pay.md) | Farmers will pay up to 20% of the subsidy | weakened | Not tested with farmers. The free alternatives make it unlikely for money the farm already gets. |
| [a06](01_assumptions/a06-lead-farm-profile.md) | Some farm profile makes the numbers work | weakened | No profile passes our own farmer-payback screen. The least bad is a sloped, rainfed olive farm of 30 hectares or more that still tills, in Castilla-La Mancha or Extremadura. |
| [a07](01_assumptions/a07-practices-feasible.md) | The practices work on the ground | weakened | Starting from bare soil, the ministry's costing of a ground cover is higher than the payment. No measured Spanish yield effect of covers on rainfed olives or vines was found. |
| [a08](01_assumptions/a08-soil-data-has-buyer.md) | Someone pays for soil data | weakened | No payer found for what a low-cost node measures. Carbon rules require laboratory samples or validated models. |
| [a09](01_assumptions/a09-unit-economics.md) | The fee covers the cost of serving a farm | weakened | About 1,110 euros of fee a year on 50 hectares against an estimated 1,200 euros of cost. Break-even near 55 hectares. |
| [a10](01_assumptions/a10-new-money-exists.md) | The farm has subsidy it does not already receive | weakened | 223,672 farmers already claimed the tree-crop cover payment on 2.25 million hectares in 2024. We had not written this assumption down until the research exposed it. |
| [a11](01_assumptions/a11-cooperatives-as-channel.md) | Co-operatives will let a consultant sell through them | untested | Needs conversations with co-operatives. |

## The three facts that decided it

1. **There is little new money to share.** Only one eco-regime payment is made per hectare, and most eligible land already receives one. A fee on money the farmer already gets has no justification.
2. **The paperwork is not the barrier.** Filing is nearly free and widely available. Where farmers still till, the likely reason is that establishing cover costs more than the payment; why they have not joined was not established.
3. **The second revenue line did not appear.** Without a buyer for sensor data, the node is a cost.

## What we would do instead

1. **Screen for new money first.** Read the farm's latest application before anything else. The research suggests a threshold of about 6,000 euros a year of subsidy the farm does not yet receive.
2. **Charge only on new money.** Never on payments the farm already had.
3. **Go through co-operatives.** They hold the relationship and the application data.
4. **Aim the sensor at the water question.** Compare soil moisture under ground cover and under bare soil on the farmer's own land. No measured Spanish data on this was found. Who would pay for it is unproven.
5. **Interview before building.** The script we would have used is in [02_research/output/farmer-interview-script.md](02_research/output/farmer-interview-script.md).

## Where the evidence is

| Question | File | Second check |
|---|---|---|
| Spanish payment rates | [spain-rates.md](02_research/output/spain-rates.md) | not completed |
| Olive and vineyard farm profiles | [olive-vineyard-profiles.md](02_research/output/olive-vineyard-profiles.md) | pass |
| Which farm profiles pay best | [farm-profile-ranking.md](02_research/output/farm-profile-ranking.md) | pass |
| Who already files and advises, and at what price | [incumbents.md](02_research/output/incumbents.md) | pass |
| Is a percentage fee legal | [fee-legality.md](02_research/output/fee-legality.md) | pass |
| Cost and revenue per farm | [unit-economics.md](02_research/output/unit-economics.md) | pass |
| Who buys soil data | [soil-data-buyers.md](02_research/output/soil-data-buyers.md) | pass |
| Will EU funding last | [eu-policy-durability.md](02_research/output/eu-policy-durability.md) | pass |
| UK schemes | [uk-schemes.md](02_research/output/uk-schemes.md) | pass |

Each file has a matching `.check.md` whose first line is `pass` or `fail`, followed by what the checker corrected.

Also here: the [financial model](03_model/output/Sylva_Financial_Model_v2.xlsx) and the [list of gaps between the model and the research](03_model/output/model-gaps.md), and the [pilot deck](04_pitch/output/Sylva_Pilot_Deck.pptx) and [pilot one-pager](04_pitch/output/pilot-one-pager.md). The model and the deck were written before the research and show the original plan; they are not corrected to match the findings.

## Limits

- Desk research from public sources, done with AI research agents and fact-checked against those sources. No interviews.
- Several verdicts rest on not finding something (a buyer, a competitor's product). They are marked weakened, not refuted, for that reason.
- The cost of serving a farm is an estimate on unsourced assumptions.
- Payment rates are 2026 provisional figures and change each year.
