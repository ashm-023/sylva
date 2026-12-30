# us-market.md - would the Sylva model work in the United States, or anywhere else?

Desk research, 22 December 2026, version 2, by AI research agents. The deciding figures were re-checked at source; no separate reviewer has tried to refute this file, so there is no `.check.md`. Not legal advice. **verified** = read at the source; **computed** = our query of the public USAspending API; **single-source** = one secondary source or a search excerpt.

Terms: **EQIP** pays farmers for specific conservation practices. **CSP** pays a yearly amount for five years for whole-farm stewardship. **NRCS** is the USDA agency that runs both. A **TSP** is a technical service provider certified by NRCS.

## Answer

One version could make money: a 20% success fee on large CSP contracts (over $100,000) in a few plains and western states. It breaks even at about 14 wins per 100 applications with cheap labour and 24 with contractor-priced labour. Recent state award rates ranged from 12% to 95%, so profit is likely but not certain. Ordinary farms lose money. Version 1 of this file preferred a flat $3,000 fee paid by a firm; the evidence below no longer supports that.

Nobody has shown that a consultant raises a farm's odds of winning, or that these farmers would pay 20%. Both need a small pilot.

## Assumptions tested

| # | What must be true | Result | Evidence |
|---|---|---|---|
| 1 | Farms struggle to get this money | **Supported** | FY2025: 24% of EQIP and 37% of CSP applications won (verified, [Agri-Pulse](https://www.agri-pulse.com/articles/24870-oversubscription-in-eqip-csp-increased-in-fiscal-2025-analysis-finds)). Paperwork was called a barrier by 78-82% in a 162-response Pennsylvania survey (verified, [SARE](https://projects.sare.org/project-reports/gne20-227/)). |
| 2 | Our help raises the win rate | **Unproven** | No study compares assisted and unassisted farms. Practice choice can change the score; location and site vulnerability cannot. In 2017-22 about 39% of EQIP applications were neither funded nor valid-but-unfunded (verified, [farmdoc](https://farmdocdaily.illinois.edu/2023/09/farm-bill-2023-nrcs-backlogs-and-the-conservation-bardo.html)); causes unpublished. |
| 3 | Contracts are big enough for the fee | **Only large ones** | FY2025 median about $24,000 EQIP and $44,600 CSP; 17.8% and 27.5% exceed $100,000 (computed, checked twice). The $53,000 EQIP mean is pulled up by a few large contracts. |
| 4 | Switching is good for the farm | **Mixed** | Cover crops without payment: -$49 corn, -$38 soy per acre in Iowa (verified, [SARE](https://projects.sare.org/project-reports/lnc15-375/)). Reduced tillage and lower nitrogen did as well or better in Illinois farm data (verified, [PCM](https://www.precisionconservation.org/wp-content/uploads/2026/06/PCM_Data_Book_2026.pdf)). |
| 5 | Farms keep the practice | **Weak** | Of operations with cover crops in 2012, 48% reported them in 2017 and 27% in 2022 (verified, [ERS](https://ers.usda.gov/media/20826/eib-293-report-summary.pdf)). |
| 6 | An agricultural firm pays us per farm | **Unproven, leaning no** | No example found. Firms hire their own advisers, often grant-funded. Taranis has offered retailers a success-fee service at no upfront cost. FarmRaise is hiring to launch a partner-branded service (verified, [job ad](https://jobs.uluventures.com/companies/farmraise-2/jobs/97784248-head-of-customer-success)). |
| 7 | Someone buys the sensor data | **No** | No US buyer of low-cost sensor data found. USDA's 2026 rule for low-carbon fuel crops says in-field soil carbon monitoring "is not appropriate for this rule" (verified, [Federal Register](https://www.govinfo.gov/content/pkg/FR-2026-06-29/html/2026-13092.htm)). |
| 8 | Someone buys the sensor | **Not this version** | EQIP practice 449 paid $2,517 per sensor with telemetry in Missouri FY2026 (verified). The node reads one depth; its probe type was off by 8.9-12.9 percentage points in a 2026 lab study (verified, [MDPI](https://www.mdpi.com/2073-4441/18/12/1431)). NRCS must approve devices (single-source). |
| 9 | The funding lasts | **Nationally yes, per state no** | See below. |
| 10 | A percentage fee is legal | **No ban found, not cleared** | See Rules. |

## Where the numbers work

| CSP | FY2022 award rate | FY2025 award rate | FY2025 contracts | Over $100,000 |
|---|---|---|---|---|
| Nebraska | 14% | 95% | 262 | 147 |
| Montana | 18% | 39% | 132 | 111 |
| North Dakota | 18% | 37-38% | 179 | 148 |
| South Dakota | 12% | about 42%, sources conflict | 291 | 181 |
| New Mexico | 32% | about 60% | 76 | 61 |
| Oregon | 28% | 62-65% | 196 | 120 |

FY2022 from [IATP 2023](https://www.iatp.org/still-closed-out), FY2025 from [IATP 2026](https://www.iatp.org/sites/default/files/2026-05/onestepforwardtwostepsback.pdf); contract counts computed. FY2025 rates include backlog and probably overstate a new applicant's odds. These six states had about 770 contracts over $100,000, so 100 clients a year is a large share.

## Financial model

Script: [us_model.py](../../03_model/output/us_model.py). Our untested assumptions: 30 hours per application, 8 support hours per winner per year, $55 to $115 per hour, $120,000 fixed cost, 85% of contract value paid.

| Break-even per 100 applications | $55/hour | $115/hour |
|---|---|---|
| Large CSP ($150,000), 20% fee | 14 wins | 24 wins |
| Same, partner keeps 30% of the fee | 20 | 37 |
| Same, 10% fee | 30 | 61 |
| Average EQIP ($53,000), 20% | 41 | 79 |
| Typical EQIP ($24,000), 20% | impossible | impossible |
| Flat $3,000 from a firm | 89 farms a year | never |

| Case, all inputs varied | Trials in profit | Middle result |
|---|---|---|
| Large CSP, 20%, 100 applications | 78% | +$191,000 |
| Same, partner keeps 30% | 44% | -$29,000 |
| Same, 10% fee | 14% | -$176,000 |
| Small start: 40 large CSP, $40,000 fixed cost | 79% | +$85,000 |
| Bad years (12-18% win rate) | 10% | -$160,000 |
| Average EQIP, 20% | 0% | -$280,000 |
| Firm pays $3,000 flat, 100 farms | 2% | -$128,000 |
| Firm pays $4,500 flat, 100 farms | 60% | +$23,000 |

These percentages describe the model's assumptions, not the real world. They are lifetime results for one year's clients. Cash is negative first: at a 25% win rate, 100 applications a year needs about $596,000 before turning positive in year four. The small start needs about $186,000 at a 30% win rate.

## Is the funding consistent?

- Mandatory funding is set through FY2031. The 2026 farm bill, reported signed on 23 December (single-source, [tracker](https://farmbill2.com/)), sets CSP at $1.200bn (FY2027) rising to $1.385bn, and EQIP at $2.495bn rising to $3.455bn ([H.R. 11270](https://www.congress.gov/119/bills/hr11270/BILLS-119hr11270eh.htm), verified; rows matched to programs by us).
- **Payment caps are back.** For contracts signed in FY2027-2031, one person or legal entity can receive at most $200,000 from CSP and $450,000 from EQIP in total (verified from the bill and the law it extends: [CSP](https://www.law.cornell.edu/uscode/text/16/3839aa-24), [EQIP](https://www.law.cornell.edu/uscode/text/16/3839aa-7)). The model's $150,000 contract still fits, but only about once per farm in that period.
- In January 2025, 30,715 contracts worth about $2.3bn were frozen for roughly two to four months or more (verified, [NSAC](https://sustainableagriculture.net/blog/trump-denies-over-2-billion-in-payments-owed-to-30000-farmers/)).
- The Regenerative Pilot ($1bn for FY2027) is carved out of EQIP and CSP and appears to be an administrative choice, not law.
- Several states' FY2027 cutoffs have passed (single-source), so new clients may be looking at FY2028.

## Rules

- No federal ban or cap on a private percentage fee was found in 7 CFR 652, 1400, 1404, 1466 or 1470. The current TSP agreement and contract appendices could not be opened.
- **Trap:** the 2023 EQIP contract appendix has the farmer agree not to engage a certified TSP before NRCS signs. The December 2025 CSP appendix says the same (verified, [appendix](https://nrcs-prod.azureedge.us/sites/default/files/2026-03/CSP%201202%20Appendix%20December%202025%201_0.pdf)).
- The new law lets approved private and state bodies certify TSPs, and requires a faster certification route within 180 days (verified, same bill, section 2502).
- CSP pays after 1 October for the previous year. If a contract is terminated, payments can be recovered with interest plus 10% damages.

## Competitors

The market is lightly served: not empty, not taken. No private firm found publishes a win rate. The NRCS provider registry was not searched, so small local firms are probably missing.

| Who | Offer | Price | Threat |
|---|---|---|---|
| [Centrol Crop Consulting](https://centrolcrop.com/environmental-services/) | CSP guidance, enhancement choice, records and contract management; certified EQIP staff. Since 1979, 55 consultants, serving MN, SD, IA (verified) | Not published | High in South Dakota |
| Taranis | EQIP and CSP applications sold through retailers. Its homepage no longer lists the service; no results published | 20% on success | High if still active |
| [PowerFlex](https://powerflexfence.com/pages/ranch-consulting) | Whole-ranch transition: grazing plan, enterprise budget, EQIP application support (verified) | From $12,500 flat | Medium |
| [AgSpire](https://agspire.com/implementation/) | Corporate-funded programmes for ranchers, enrolling in NE, MT, ND, SD; has certified providers. Its pages do not name CSP or EQIP (verified) | Not stated | Medium |
| [American Farmland Trust](https://farmland.org/resilient-grazing-network) | Up to 50 hours of help including EQIP and CSP access. TX (part), KS, MO now; CO 2027; OR 2028 (verified) | Free, and pays $2,500 plus $2 an acre a year | High where it operates |
| NRCS | Application help and the conservation plan | Free | Always present, but staff fell 23% in a year |
| FarmRaise | Charged 10% in 2022, now software; launching a service for partner firms | From $36 a month | Watch |

**Gap:** nobody found combines large CSP contracts, a success fee, independence from product sales and published win rates.

## What the service must include

CSP does not need a farm to switch. The farm must already meet the threshold on at least two priority concerns, then add some activities (verified, [NSAC guide](https://sustainableagriculture.net/wp-content/uploads/2025/03/CSP-2025-FINAL.pdf)). Farms starting from conventional practice fit EQIP or the Regenerative Pilot better, where the model shows ordinary contracts are too small.

NRCS develops the CSP plan itself (verified, [CSP manual](https://directives.nrcs.usda.gov/sites/default/files2/1730916811/Subpart%20Q%20-%20Conservation%20Stewardship%20Program%20%28CSP%29.pdf)), so a private plan is mostly redundant.

| | Service | Hours per client (our estimate) |
|---|---|---|
| Must have | Eligibility screen, forms, evidence, choice of activities, payment-versus-cost sheet, NRCS follow-up | 22-33 |
| Must have | Yearly proof reminders for winners | 6-10 a year |
| Some clients | Subcontracted range specialist or agronomist, when an activity requires one; farm pays | 8-24 |
| Some clients | Simple cash-flow for costly changes, separate fee | 6-12 |
| Leave out | Full transition plan, coaching, in-house agronomist, sensors | 0 |

No survey was found showing farmers want to buy financial planning.

## Other countries

No other country passed all four tests (large payments, hard to win, percentage fees in use, stable funding) for regenerative payments. Success fees of about 2-8% are established for farm investment grants in Romania, Italy and Poland. England's Harvest Line advertises 10-15% but shows no clients. Australian soil carbon developers take 10-35% of credits, a different business. South Korea was not adequately researched. A wider search on 2026-12-30, including US low-carbon corn, reached the same result: see [hard-to-qualify-schemes.md](hard-to-qualify-schemes.md).

## Pilot that would settle it

1. Get the partner firm's past applications: state, year, funded or not, contract value.
2. Ask 10 farms of the right size whether they would sign a 20% success-fee agreement.
3. Pay a US agricultural lawyer to check the fee, the TSP trap and state law.
4. Run 10-20 applications, log the hours, and compare wins with the state's rate.

Stop if fewer than 3 of the 10 farms would sign, the lawyer says no, or an application takes more than 60 hours.
