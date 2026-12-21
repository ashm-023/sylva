# unit-economics.md - does Sylva's fee per farm cover the cost of winning and serving that farm?

Serves assumption a09. Research date and access date for every URL: 20 December 2026. Status marks: **verified** (primary source opened and the figure seen), **single-source** (one non-primary source, or a primary source seen only through a search summary), **unverified** (could not confirm). Anything marked **estimate** is this file's own arithmetic or judgement, not evidence. This version was corrected after two independent reviews on 20 December 2026; see `unit-economics.check.md`.

## Answer

Not as modelled, and the fee base is a bigger problem than the costs. At the 20% cap a 50 ha medium-slope olive grove yields at most about €1,110 a year (FEGA 2026 provisional rates, verified; rates have slipped about 1.5% a year since 2024). Estimated cost to serve is about €1,200 a year with overheads, so break-even is roughly 55 ha on medium slopes, 40 ha steep, 87 ha flat. The average woody-crop claimant enrols 10 ha. Worse, 223,672 growers already claimed the woody-crop eco-regime on 2.25 million ha in 2024 and only one payment is made per hectare, so most farms have little new subsidy to share; co-ops file free. Act: screen on €6,000 a year of subsidy the farm does not yet receive, look first at groves still tilled (about 30% of Andalusian olive area), reach small farms only through co-operatives. Confidence: high on rates and uptake, low on costs, which are estimates.

## 1. What the model currently assumes

Read from `venture/03_model/output/Sylva_Financial_Model_v2.xlsx` (sheets Model, Hardware, Rollout, Pilot budget). Per-farm inputs are the Spain column; the staffing ratios further down use the Rollout sheet's Spain plus England totals, because the sheet does not split staff by country. The workbook itself labels fees, node counts and costs to serve as "Sylva team assumptions, not sourced". All cells below were re-read by the first reviewer and match.

| Input | Model value | Cell |
|---|---|---|
| Farm size | 50 ha | Model B9 |
| Eco-regime subsidy | €111.06/ha/yr (blend of €133.94 on first 15 ha, €101.26 above) | Model B10 |
| Policy haircut | 0% | Model B11 |
| Years the subsidy is paid | 10 of 10 | Model B13 |
| Success fee | 15% of subsidy per year | Model B15 |
| Cap on everything the farmer pays | 20% of subsidy over 10 years | Model B18 |
| Transition plan fee (one-off) | €800 | Model B16 |
| Agronomist cost per plan | €400 | Model B17 |
| Soil nodes per farm | 4, plus 1 hub | Model B20 |
| Node retail price / hub retail price | USD 75 / USD 49 (about €66 / €43) | Hardware B31, B46 |
| Node landed cost | USD 46.62 at 100 units; USD 26.57 at 1,000 (computed from the sheet) | Hardware B27, C27 |
| Hub landed cost | USD 22.00 at 100; USD 13.80 at 1,000 | Hardware B45, C45 |
| One-off tooling, certification, jigs | USD 18,500 (certification USD 8,000) | Hardware B54, B51 |
| Monitoring fee | €24 per node per year (€96 per farm) | Model B23 |
| Recurring cost per farm | €247/yr (5 lab samples at €35, one €60 visit, €3 cloud per node) | Model B28-B31 |
| Cost to sign one farm | €150 | Rollout C44 |
| Agronomy lead, fully loaded | €45,000/yr | Rollout G39 |
| Sales and farmer success, fully loaded | €38,000/yr | Rollout G40 |
| Active farms, Spain | 10, 100, 300, 600, 1,000 (years 1-5), no churn | Rollout B5:F5 |
| Agronomist day rate (pilot) | €450 | Pilot budget C13 |

What this produces for the 50 ha farm (computed from the formulas): subsidy €5,553/yr; success fee €833/yr; monitoring €96/yr; recurring revenue €929/yr; recurring cost €247/yr; ten-year take €10,397, which is 18.7% of the ten-year subsidy.

Two things the per-farm view hides (both use Spain plus England totals). First, the Rollout sheet carries sales staff separately, so the model's real cost to sign a farm is not €150: in year 2 it is (1 x €38,000 + 120 new farms x €150) / 120 = about €470, and in year 5 (10 x €38,000 + 800 x €150) / 800 = about €625 (**estimate** from the sheet's own numbers; the staff line is labelled "farmer success + sales", so it somewhat overstates pure acquisition cost). Second, year 5 has 6 agronomy leads for 1,800 active farms and 800 new plans, which is 300 active farms and 133 new plans per lead.

## 2. Eco-regime rates and rules used for the fee calculation

An eco-regime (ecorregimen) is a voluntary yearly payment per hectare under Spain's CAP Strategic Plan (PEPAC, which runs 2023-2027) for a listed practice. For olive groves the relevant practice is plant cover between the trees (cubiertas vegetales en cultivos lenosos), paid at different rates by slope. FEGA is the Spanish paying-agency coordinator that sets the unit amounts each year. Tramo 1 is the first block of hectares, paid at the full rate; tramo 2 is every hectare above it, paid at a lower rate. Real Decreto 1048/2022 is the royal decree that sets the rules for these payments.

Rates. All rows below were read directly from the table on page 3 of FEGA's note by both reviewers. They are "revised provisional" amounts; the definitive amounts follow after April 2027.

| Item | Tramo 1 (first 15 ha) | Tramo 2 (above 15 ha) | Year | Status | Source |
|---|---|---|---|---|---|
| Woody crops, flat land (slope under 5%), peninsular, without top-up | €58.19/ha | €40.733/ha | 2026 revised provisional | verified | https://www.fega.gob.es/sites/default/files/files/document/NOTA_WEB_Ecorregimenes_Ca_2026_PRIMER_PAGO.pdf |
| Same, with the multi-year top-up | €83.19/ha | €65.733/ha | 2026 | verified | same |
| Woody crops, medium slope (5% to under 10%), peninsular, without top-up | €108.94/ha | €76.258/ha | 2026 | verified | same |
| Same, with top-up (the model's case) | €133.94/ha | €101.258/ha | 2026 | verified | same |
| Woody crops, steep slope (10% or more) and terraces, peninsular, without top-up | €158.11/ha | €110.677/ha | 2026 | verified | same |
| Same, with top-up | €183.11/ha | €135.677/ha | 2026 | verified | same |

Rules.

| Rule | Status | Source |
|---|---|---|
| FEGA published the revised provisional amounts on 18 November 2026; they are used for the first balance payment from 1 December, up to 90% of the aid; the definitive amount is set from data the regions send in April 2027 | verified | same FEGA note |
| No later eco-regime note had been published by FEGA as of 18 December 2026 (its news list shows nothing on eco-regimes after 18 November) | verified | https://www.fega.gob.es/es/noticias |
| Multi-year top-up (complemento de plurianualidad): a fixed €25/ha for plant cover and direct sowing | verified | same FEGA note; Real Decreto 1048/2022 art. 42, https://www.boe.es/buscar/act.php?id=BOE-A-2022-23048 |
| A farm applying for the first time, or adding new parcels, gets the top-up in the first year against a commitment to repeat the practice on the same parcels the next campaign; if it does not, the top-up is deducted. In later years the payment depends on the same practice having been done on the same parcel the year before | verified (consolidated BOE text, read through a page-extraction tool) | https://www.boe.es/buscar/act.php?id=BOE-A-2022-23048 (art. 42) |
| Only one eco-regime payment per hectare, however many practices are carried out on it | verified (same reading method) | same, art. 23.6 |
| What the practice requires in woody crops: a living cover for at least four months between 1 October and 31 March; at least 40% of the free width between canopies and never under 0.5 m (1 m more on slopes of 10% or more unless terraced); mechanical management or grazing, residues left as mulch; no herbicides on the cover strip; entries in the farm notebook. Slope class is taken from SIGPAC, the official parcel register. No soil sensor or soil test is required | verified (same reading method) | same, arts. 38-42 |
| Redistribution rule: every eco-regime gets at least the planned amount on tramo 1 and 70% of it on tramo 2 | verified | FEGA note (art. 126 mechanism) |
| The eco-regime articles were last amended by Real Decreto 916/2025 of 14 October 2025. The decree as a whole shows a later update dated 8 July 2026; what it changed was not identified, but it is not in the eco-regime articles read (arts. 10-85) | verified for the dates; content of the July 2026 change not found | same BOE page |

The tramo 2 rate (76.258) is exactly 70% of tramo 1 (108.94) in every slope class. That is the floor the redistribution rule guarantees, so the woody-crop amounts are sitting at their minimum, not above it. It does not by itself show that woody-crop applications exceed the planned area: in 2024 they did so only on steep land (section 3.1). The stream `spain-rates.md` owns these figures; they are repeated here only to compute fees.

Rate trend (added in the final review). The unit amount has fallen a little each year, so holding the 2026 rate flat for ten years is optimistic even before the plan ends in 2027.

| Woody crops, medium slope, peninsular, without top-up | Tramo 1 | Tramo 2 | Status | Source |
|---|---|---|---|---|
| 2024 definitive (equal to the planned amount for 2024) | €112.23/ha | €78.561/ha | verified (text of FEGA's 2024 eco-regime report, table 21) | https://www.fega.gob.es/sites/default/files/files/document/261014_Informe_sobre_los_regimenes_en_favor_del_clima_y_medio_ambiente_2024_v2.2.pdf |
| 2025 definitive (note of 19 May 2026) | €110.56/ha | €77.392/ha | verified | https://www.fega.gob.es/sites/default/files/files/document/260519_NOTA_WEB_EERR_SEGUNDO_SALDO_C2025.pdf |
| 2026 revised provisional (note of 18 November 2026) | €108.94/ha | €76.258/ha | verified | FEGA note above |

That is a fall of about 1.5% a year (**estimate** from the three rows). Flat land moved 60.08, 59.12, 58.19 and steep land 162.74, 160.39, 158.11 over the same years. The 15 ha threshold and the €25 top-up did not change.

## 3. Fee per farm at the 20% cap

Arithmetic on the verified rates in section 2, reproduced by the first reviewer. "Cap per year" is 20% of one year's eco-regime payment, the most Sylva can take on average per year for plan, sensors, success fee and monitoring together. These are what-if figures (**estimates**): they assume the farm earns the multi-year top-up every year for ten years at provisional 2026 rates, although the current plan ends in 2027.

| Farm size | Subsidy/yr, medium slope | Cap/yr | Cap over 10 yrs | Subsidy/yr, flat | Cap/yr, flat | Subsidy/yr, steep | Cap/yr, steep |
|---|---|---|---|---|---|---|---|
| 10 ha | €1,339 | €268 | €2,679 | €832 | €166 | €1,831 | €366 |
| 30 ha | €3,528 | €706 | €7,056 | €2,234 | €447 | €4,782 | €956 |
| 50 ha | €5,553 | €1,111 | €11,106 | €3,548 | €710 | €7,495 | €1,499 |
| 150 ha | €15,679 | €3,136 | €31,358 | €10,121 | €2,024 | €21,063 | €4,213 |
| 500 ha | €51,120 | €10,224 | €102,240 | €33,127 | €6,625 | €68,550 | €13,710 |

Without the multi-year top-up every figure falls by €25/ha (50 ha, medium slope: €4,303/yr subsidy, €861/yr cap).

### 3.1 How much of this money farms already receive (added in review)

The table above is the cap on the whole eco-regime payment. Whether Sylva can charge on the whole payment depends on whether the farm was already receiving it.

| Evidence | Figure | Year | Status | Source |
|---|---|---|---|---|
| Single applications (the yearly CAP claim) filed in Spain | 563,095 | 2026, provisional | verified | https://www.lamoncloa.gob.es/serviciosdeprensa/notasprensa/agricultura/Paginas/2026/280726-solicitud-unica-pac.aspx (note of 28 July 2026) |
| Share of applicants for basic income support who also applied for an eco-regime | 82% (81% in 2025) | 2026, provisional | verified | same |
| Area under eco-regimes | 19.2 million ha, 88% of the area declared for basic income support | 2026, provisional | verified | same |
| Woody-crop eco-regimes (plant cover or shredded-pruning cover), all Spain: beneficiaries, area, amount paid | 223,672 beneficiaries; 2,247,733 ha; €283.3 million | 2024 | verified (text of FEGA's report, table 19; see note below) | https://www.fega.gob.es/sites/default/files/files/document/261014_Informe_sobre_los_regimenes_en_favor_del_clima_y_medio_ambiente_2024_v2.2.pdf |
| Same, by slope class: beneficiaries / area | flat 95,466 / 665,732 ha; medium 119,104 / 552,040 ha; steep and terraces 173,529 / 1,029,962 ha | 2024 | verified (same) | same |
| Area enrolled against the area Spain's plan expected | flat 665,732 of 1,037,886 ha (64%); medium 552,040 of 647,089 ha (85%); steep 1,029,962 of 894,840 ha (115%) | 2024 | verified (same, table 20) | same |
| Change from 2023 to 2024 | paid area fell in all three slope classes, most on flat land (-3.9%; beneficiaries -4.5%) | 2024 | verified (same, section 2.3.3) | same |
| Andalucia, plant-cover practice only: beneficiaries / area | flat 36,713 / 220,318 ha; medium 61,086 / 283,501 ha; steep 111,136 / 747,527 ha; total 1,251,346 ha | 2024 | verified (same, tables 22-24) | same |
| Andalucia, shredded-pruning (inert) cover: area | 34,211 + 42,262 + 104,742 = 181,215 ha | 2024 | verified (same, tables 25-27) | same |
| Olive area: Spain / Andalucia | 2,830,330 ha / 1,656,968 ha | 2024 | verified in the text of MAPA's "Analisis de las plantaciones de olivar en Espana 2024" (ESYRCE survey); the document's own URL was not re-located, the survey's page is given | https://www.mapa.gob.es/es/estadistica/temas/estadisticas-agrarias/agricultura/esyrce/ |
| How olive soil is managed, Spain: spontaneous plant cover / minimum tillage / traditional tillage / no tillage | 41.3% (1,168,258 ha) / 30.9% / 9.3% / 9.3% | 2024 | verified (same document, table 8) | same |
| Same, Andalucia: spontaneous plant cover / minimum tillage / traditional tillage | 943,370 ha / 403,620 ha / 86,427 ha, which is 57% / 24% / 5% of Andalucia's olive area | 2024 | verified for the hectares (same document); percentages are this file's arithmetic | same |
| Uptake among olive growers in Jaen province specifically | not found | - | - | - |

Note on method: FEGA's 2024 report is larger than the fetch tool's limit, and MAPA's olive document was not re-downloaded. Both were read as text extracted from the official PDFs earlier in this research run, not opened afresh by the final reviewer.

Reading (**estimate**). Three things follow from the 2024 data.

- The typical claimant is small. 2,247,733 ha over 223,672 beneficiaries is 10 ha each, and €283.3 million is about €1,270 each per year. Twenty per cent of that is about €250 a year, which is the most the average existing claimant could ever pay Sylva.
- Most sloped woody land is already in. Steep land is enrolled above plan. In Andalucia the enrolled woody area (1.43 million ha with both practices) is equal to 86% of the region's olive area; it also includes almonds, vines and citrus, so the olive share is lower and was not found, but plant cover is clearly the norm, not the exception.
- There is still room, and it is where the practice is a real change. About 490,000 ha of Andalusian olives (30%) are still tilled, and flat and medium-slope land is enrolled below plan. These are the farms where the eco-regime payment would be new money. They are also the farms that have had four campaigns to join and have not, on flat land for a payment of only €58-83/ha, so expect a harder sale and a real agronomic cost to the farmer.

The national figures do not prove that a given olive farm already claims plant cover. They make it the default assumption. Combined with the one-payment-per-hectare rule, the new money Sylva can bring to a 50 ha medium-slope farm is:

| Starting position of the farm | New subsidy per year | 20% of new subsidy |
|---|---|---|
| Claims no eco-regime on its olive area | €5,553 | €1,111 |
| Already claims plant cover but not the multi-year top-up | €1,250 (50 ha x €25) | €250 |
| Already claims plant cover with the top-up | €0 | €0 |

Correction made in the final review: an earlier version read the 70% tramo 2 rate as proof that woody-crop practices are applied for on more area than planned. FEGA's 2024 data show that is true only for steep land; flat and medium-slope land were under plan. What the 70% does show is that the amounts are at the guaranteed floor. Eco-regime money is a fixed national envelope (indicative yearly allocations for the three woody-crop schemes: €73.3 million flat, €79.5 million medium, €155.2 million steep; verified in the same report), so extra hectares do not add money to the system. Whether more enrolment would push woody-crop amounts below the floor was not established.

## 4. Evidence on each cost input

### 4.1 Agronomist cost and capacity (Spain)

An ingeniero agronomo is a university-qualified agricultural engineer; a tecnico agricola is the shorter-degree equivalent. Spain has two long-standing group advisory structures that show how many farms one technician covers: ATRIA (agrupaciones para tratamientos integrados en agricultura, farmer groups that share a pest-management technician; called ATESVE in Extremadura) and API (agrupaciones de produccion integrada, groups certified under integrated production rules).

| Evidence | Figure | Year | Status | Source |
|---|---|---|---|---|
| Mean annual gross earnings, occupation group C "otros tecnicos y profesionales cientificos e intelectuales" (the group that contains engineers, including agricultural engineers) | €45,513.91 | 2024, published 28 May 2026 | verified (figure); the group label is truncated in the press note and the full name comes from INE's occupation classification | https://ine.es/dyngs/Prensa/es/EAES2024.htm |
| Mean annual gross earnings, group B (health and teaching professionals; not the right group for an agronomist) | €40,554.53 | 2024 | verified | same |
| Mean annual gross earnings, group D "tecnicos; profesionales de apoyo" (support technicians) | €34,917.46 | 2024 | verified | same |
| Mean / median annual gross earnings, all workers | €29,540.26 / €24,497.17 | 2024 | verified | same |
| Collective agreement for engineering firms and technical offices (XX Convenio), minimum total annual pay, level 1 (highest) / level 2 | €28,664.12 / €22,224.26 | 2024 tables; a 2025 or 2026 table was not found | verified | https://www.boe.es/diario_boe/txt.php?id=BOE-A-2024-5873 |
| Employer social security on top of gross salary, permanent contract, before accident cover | 30.65% (23.60 common + 5.50 unemployment + 0.20 FOGASA + 0.60 training + 0.75 MEI) | 2026 | verified for the first four components on the Seguridad Social page for 2026, which cites Orden PJC/297/2026 of 30 March; the 0.75% MEI employer share is shown on that page for other schemes, not in the general-scheme table. Accident cover (AT/EP) is extra | https://www.seg-social.es/wps/portal/wss/internet/Trabajadores/CotizacionRecaudacionTrabajadores/36537 |
| Extremadura ATESVE: 126 technicians advise 16,815 farms and 368,579 ha (pest management only, group-based, partly publicly funded) | 133 farms and 2,925 ha per technician | 2024 | verified | https://www.mapa.gob.es/ca/dam/jcr:65b6249d-9b9a-4330-bf3e-f41a6e96a036/Informe%20de%20necesidades%20de%20asesoramiento%20en%20Sanidad_vegetal_vf.eae87bcb7e66943c716a4ea20d9a631b.pdf |
| Comunitat Valenciana ATRIA: minimum 10 farmers and 200 ha of olives per technician; eligible cost on the "olivo, subtropical" row falls from €9,736.40 in year 1 to €1,947.27 in year 5 | - | 2024 | verified (corrected in review: the earlier figures of €6,490.93 and €1,298.19 belong to the rice row of the same table, A.11) | same MAPA report |
| Andalucia, draft integrated-production rules for olives: one technical service may cover at most 2,500 ha. A "homogeneous zone", limited to 300 ha in olives, is a pest-risk monitoring unit, not a planning or advisory unit | 2,500 ha | draft order "de 2026", day and month blank; "10-06-2026" appears only in the file name | verified (draft, not in force) | https://www.juntadeandalucia.es/sites/default/files/2026-08/Borrador%2010-06-2026.pdf |
| Andalucia pays advisory bodies a unit cost per basic CAP advisory service delivered | €126.41 per service; €6,000,000 budget, enough for roughly 47,000 services; 7,000 is the maximum number of eligible services at provincial level, not the total | call of 16 Sept 2025, charged to the 2026 budget | verified | https://juntadeandalucia.es/boja/2025/183/2 |
| Freelance agronomist day or hour rate in Spain | not found | - | - | see "Not found or unverified" |

Reading. The model's €45,000 fully loaded agronomy lead corresponds to a gross salary of about €34,400 (**estimate**: 45,000 / 1.3065). That sits above the collective-agreement floor and at the support-technician mean, but about 24% below the mean for the occupation group that contains engineers. A mean-paid engineer-grade professional costs about €59,500 loaded (45,513.91 x 1.3065) before accident cover, a vehicle and travel. Call it €55,000-65,000 all-in, or €250-295 per working day at 220 days a year (**estimate**). A junior hire could cost less; the model's €45,000 is the low end, not the middle.

Capacity. The public benchmarks describe light-touch, group-based pest advice: 130 farms or 2,500-2,900 ha per technician. Sylva's work per farm is heavier: an individual ten-year plan and the first claim. If a plan plus first filing takes 3-4 agronomist days (farm visit with travel, desk design, farmer sign-off, parcel-by-parcel claim), one agronomist can produce 40-60 new plans a year while keeping about 100 existing farms renewed (**estimate**; no published benchmark for transition-plan throughput was found, and the 3-4 days is this file's assumption). The model's year-5 load of 133 new plans and 300 active farms per lead is two to three times that.

Cost per plan. At 3-4 days: €750-1,180 with an employee, €1,350-1,800 at the model's own €450 freelance day rate (**estimate**). The model's €400 buys less than one freelance day.

### 4.2 Customer acquisition

No published, measured customer-acquisition cost for a Spanish or European farm-advisory or agtech company was found. What exists:

| Evidence | Figure | Status | Source |
|---|---|---|---|
| Sales cycle to mid-sized farms | 3-6 months typical, 9-12+ a warning sign; another vendor says 8-18 weeks | single-source, low quality (vendor blogs; not re-checked in review) | https://cfomatrix.in/insight/unit-economics/agritech-unit-economics-13-metrics-every-agricultural-startup-must-track ; https://www.cience.com/lead-generation/agriculture/ |
| French carbon scheme CarbonAgri: consultant site visits | €2,000 per farm every five years | single-source (cited in a European Parliament study, seen via search summary; not re-checked) | https://www.europarl.europa.eu/RegData/etudes/STUD/2021/695482/IPOL_STU(2021)695482_EN.pdf |
| The model's own sales and farmer-success headcount, per signed farm | about €470 (year 2) to €625 (year 5), Spain and England combined | estimate from the workbook | section 1 |
| Farmers already have a filing channel: 563,095 single applications in 2026, 82% of basic-income applicants already claiming an eco-regime | - | verified | section 3.1 |
| Conversion rates through co-ops versus direct | not found | - | - |

A figure of USD 500-1,500 per farmer that appeared in the first draft has been moved to "Not found or unverified": neither source could be opened.

Bottom-up (**estimate**): one field sales visit costs about half a day of a €38,000 employee plus travel, roughly €130-170. Selling farm by farm, with two or three visits per signed farm and one farm in three to five signing, gives 6-15 visits and €800-2,500 per signed farm. Through a co-operative, where one meeting reaches many members and the co-op vouches for Sylva, €150-400 is conceivable. The visits-per-farm and conversion assumptions have no source. The model's €150 is only reachable through co-ops, and its own staffing plan already implies €470-625.

### 4.3 Hardware

| Evidence | Figure | Status | Source |
|---|---|---|---|
| Retail comparator: Dragino SE01-LB, a LoRaWAN soil moisture, temperature and conductivity sensor, single unit | about €93 excluding VAT at one German retailer (€92.60); dearer elsewhere (about €100-105). CE marking not checked | single-source (retailer listings via search summary) | https://exp-tech.de/en/products/dragino-se01-lb-eu868-8-lorawan-soil-moisture-ec-sensor |
| Retail comparator: Dragino LPS8v2 indoor LoRaWAN gateway | €138 excluding VAT; €204 with a 4G modem | single-source (same) | https://exp-tech.de/en/products/dragino-lps8v2-868mhz-indoor-lorawan-gateway |
| Academic LoRaWAN capacitive soil node, parts cost | about USD 74 per node | single-source (search summary of a 2026 paper; not re-checked) | https://www.mdpi.com/1424-8220/26/20/6558 |
| Cellular connectivity: 1NCE IoT SIM, one payment for 10 years, 500 MB and 250 SMS | €12, plus €1.00-2.50 for the SIM itself; excludes VAT and shipping | verified | https://www.1nce.com/en-eu/1nce-connect/pricing |
| CE marking under the Radio Equipment Directive (RED) for a LoRa device | about USD 8,000 for CE/RED in an informal forum reply dated 7 October 2018 about a LoRa gateway. It is not a quote and predates the EN 18031 cybersecurity standards | single-source, outdated, low quality | https://www.thethingsnetwork.org/forum/t/recommended-outdoor-commercial-gateways/18370?page=2 |
| RED cybersecurity standards EN 18031-1/2/3 add test scope on top of radio (EN 300 220) and EMC (EN 301 489) | no price found | single-source for scope; whether a sensor that only talks to a local hub is in scope was not confirmed | https://hardware.iot.telekom.com/Document/2721187602717538926/DEKRA%20IoT%20-%20LoRa%20CE%20Mark%20-%20Product%20Information.pdf |
| Field failure of low-cost soil nodes | no annual percentage found. Small deployments report early losses from water ingress, condensation, power faults and loose wiring; in one four-node peatland network two nodes lost their soil sensors early | single-source (search summary; not re-checked) | https://www.mdpi.com/1424-8220/24/18/6019 |

Reading (**estimate**):

- Pilot volume (tens of units, hand-built). The model's USD 46.62 per node counts 25 minutes of labour and dev-board parts. Given the USD 74 academic figure and about €93 retail for a finished product, plan on USD 60-90 per node all-in for the first fifty. For a ten-farm pilot the difference is under €2,000 and does not matter.
- 1,000 units. USD 26.57 landed is plausible as an ex-factory cost for a design that works, but it assumes copper-trace moisture sensing, a moulded cap and a 5% scrap-and-warranty reserve. The retail price of USD 75 is below the Dragino comparator, so there is no price premium to fall back on.
- Farm kit. Four nodes and a hub cost Sylva about €106 at 1,000-unit pricing and about €183 at pilot pricing, against a sale price of about €307 (Model B41). An off-the-shelf equivalent (four Dragino sensors and a gateway) is about €510-575 excluding VAT (4 x €92.60 + €138, or + €204 with 4G) with no engineering or certification cost, which is a real alternative for the first 100 farms.
- Certification. The model's USD 8,000 rests on nothing better than a 2018 forum post. The real figure is unknown until a test laboratory quotes for radio, EMC and, if in scope, cybersecurity.
- Connectivity. The model assumes the hub uses farm Wi-Fi. Many olive groves have no building with mains power and Wi-Fi within radio range; a 4G hub then needs about €14 of SIM cost for ten years plus the modem (the model's own note says about USD 9). Cheap either way.
- Replacement. A 5% reserve cannot cover a ten-year outdoor life. Assume each node is replaced at least once in ten years until the pilot shows otherwise: about €25-50 per farm per year including the visit.
- Installation. The model has no line for it. Half a day for four nodes, a hub and commissioning is about €150 with travel.
- Role in the claim. The eco-regime rules do not ask for soil measurements (section 2). The sensors add cost inside the 20% cap without adding subsidy; their value has to come from Layer 2 (see `soil-data-buyers.md`).

Hardware is a small part of the per-farm picture. Labour decides the answer.

### 4.4 What comparable services charge farmers (ceiling on willingness to pay)

The single application (solicitud unica) is the yearly CAP claim, which includes the eco-regime boxes. Entities that file it for farmers are co-operatives, farm unions, banks and private agents (gestorias).

| Service | Price to the farmer | Status | Source |
|---|---|---|---|
| CAP single application through a co-operative | free if the payment is domiciled with a partner bank, otherwise €10 + VAT (fee set in 2018, notice dated 2026; one co-op only) | single-source (page opened by the first reviewer) | https://www.cooperativadelpilar.com/paginas/Noticia.asp?idNoticia=5759 |
| CAP single application through a private agent | about €450-750; average quote €510 over 321 quotes; one provincial page shows €450 + VAT | single-source (one marketplace, seen only through a search summary; the page returns HTTP 403 to direct access). The first draft's range of €150-600 had no visible source | https://www.certicalia.com/ayudas-pac/precio |
| Public subsidy to unions and co-ops for filing help, Cantabria | at most €30 per application | single-source (press; not re-checked) | https://rfeagas.es/cantabria-ayudas-organizaciones-agrarias-cooperativas-pac-2026/ |
| Public unit cost of one basic CAP advisory service, Andalucia | €126.41 | verified | https://juntadeandalucia.es/boja/2025/183/2 |
| Carbon programme, Soil Capital (France and Belgium) | farmer keeps 70% of the sale price; pays €600 upfront plus €3/ha/yr; floor price €27.50 per unit; 20% of units held back for 10 years. The FAQ does not mention Spain | verified (re-opened in second review) | https://soilcapital.com/faq |
| Carbon programme, Soil Capital (UK) | £250 upfront plus £3/ha/yr, capped at £900 | verified | https://soilcapital.com/faq |
| Carbon programme, Agreena | issuance fee of 15% of credits, plus a sales fee of 15% of the sale price if Agreena sells on the farmer's behalf (terms guide dated 19 July 2024) | verified for the 2024 guide; current terms not checked | https://a.storyblok.com/f/296639764268761/0d31d0aebb/en-gb_contractplatformguides_terms-conditions_19072024_a4_digi.pdf |

Reading: intermediaries that create and verify new income keep 15-30% of it, so Sylva's 15% fee and 20% cap are inside market practice for new money. But filing an eco-regime claim is something a farmer gets today for nothing (co-op) to about €750 a year (private agent), regardless of farm size, and 82% of applicants already do it. Sylva's fee is about €930 a year at 50 ha and would be about €10,000 at 500 ha. The percentage is defensible only on subsidy the farm would not otherwise have received, and section 3.1 shows that this may be a small amount on most farms.

## 5. Cost to serve against the fee, and the break-even farm size

Direct cost per farm (**estimate**, Spain, built from section 4; overheads excluded). None of the "realistic" ranges is measured; plan days, visits per signed farm and conversion are this file's assumptions. Totals were recomputed in review so that they equal the sum of their components.

| Cost | Model | Estimated range | Note |
|---|---|---|---|
| Signing the farm (one-off) | €150 | €150-400 via co-op; €800-2,500 direct | 4.2 |
| Plan and first claim (one-off) | €400 | €750-1,180 employee; €1,350-1,800 freelance | 4.1 |
| Hardware cost, 4 nodes and hub, plus €150 installation (one-off) | €106-183 | €256-400 | 4.3 |
| Baseline lab samples (one-off) | €175 | €175 | lab price not checked |
| **One-off total** | **about €830-910** | **€1,330-2,775 via co-op; €1,980-4,875 direct** | |
| Yearly claim, compliance check, farmer contact | €0 in cost of sales | €125-295 (half to one agronomist day) | 4.1 |
| Yearly sampling visit, lab, hosting | €247 | €247 | unchanged |
| Node replacement reserve | inside the 5% | €25-50 | 4.3 |
| **Recurring total per year** | **€247** | **€400-590** | |
| **Ten-year direct cost** | **about €3,300** | **€5,300-10,800** (€530-1,080 per year) | |

The low end is the co-op channel with an employee writing a three-day plan; the high end is direct selling with a freelance four-day plan.

Overhead not counted above. In the model's year 5, founders, engineers, operations and tools cost €760,000 across 1,800 farms, about €420 per farm per year (**estimate** from Rollout rows 37-46, excluding the agronomy and sales staff already counted as direct cost). Fully loaded cost is therefore about €950-1,500 per farm per year, midpoint about €1,200.

| Farm size | Cap/yr, medium slope with top-up | Direct cost/yr | Result on direct cost | Result fully loaded (about €1,200/yr) |
|---|---|---|---|---|
| 10 ha | €268 | €530-1,080 | loses €260-810 | loses about €930 |
| 30 ha | €706 | €530-1,080 | from +€180 to -€370 | loses about €500 |
| 50 ha | €1,111 | €530-1,080 | +€30 to +€580 | loses about €90 |
| 150 ha | €3,136 | €800-1,620 (more zones, nodes and parcels; assumed +50%) | +€1,500 to +€2,300 | clearly positive |
| 500 ha | €10,224 | €1,330-2,700 (assumed x2.5) | +€7,500 to +€8,900 | clearly positive, if the farmer accepts the price |

Every row assumes Sylva charges on the farm's whole eco-regime payment. If the fee applies only to new subsidy and the farm already claims plant cover, the cap falls to €0-250 a year at 50 ha (section 3.1) and no farm size breaks even.

Break-even farm size (**estimate**, fee on the whole payment):

| Basis | Steep slope with top-up | Medium slope with top-up | Medium slope without top-up | Flat with top-up |
|---|---|---|---|---|
| Direct cost only (€530-1,080/yr) | 14-35 ha | 21-48 ha | 28-64 ha | 36-78 ha |
| Fully loaded (about €1,200/yr) | about 39 ha | about 54 ha | about 72 ha | about 87 ha |

The model's own screen passes farms at 30 ha. At 30 ha on medium slope the cap is €706 a year, which is inside the direct-cost range: zero margin before any overhead.

For scale, farms in Jaen average 10 ha of utilised agricultural area across 77,632 farms (verified; the data are from the Censo Agrario 2020 and cover all farm types, not only olives: https://cdn.juntadeandalucia.es/sites/default/files/inline-files/2024/08/Ja%C3%A9n%20Sector%20Agrario_2023.pdf). A 10 ha farm can pay Sylva at most about €166-268 a year under the cap depending on slope (€366 on steep land). How many olive farms exceed 50 ha is a question for `farm-profile-ranking.md`; it was not found here.

## 6. Which model inputs look optimistic, and by how much

| Input | Model | Evidence-based view | Factor |
|---|---|---|---|
| Fee base | 20% of the whole eco-regime payment for ten years | 82% of applicants already claim an eco-regime; 223,672 growers already claimed the woody-crop one on 2.25 million ha in 2024; one payment is made per hectare; on a farm that already claims plant cover the new money is €0-25/ha | up to the whole fee |
| Farm size | 50 ha | the average woody-crop eco-regime claimant enrols 10 ha and receives about €1,270 a year (2024) | 5x |
| Agronomist cost per plan | €400 | €750-1,180 (employee), €1,350-1,800 (freelance at the model's €450/day); estimate | 2x to 4.5x |
| Cost to sign a farm | €150 | €470-625 already implied by the model's sales headcount; €800-2,500 if sold farm by farm (estimate) | 3x to 15x |
| Recurring cost per farm | €247/yr | €400-590/yr (yearly claim labour and node replacement are missing); estimate | 1.6x to 2.4x |
| Farms per agronomy lead (year 5) | 300 active, 133 new plans | about 100 active and 40-60 new plans (estimate); public group-advice benchmarks of 130 farms per technician are for much lighter work | 2x to 3x understaffed |
| Agronomy lead, loaded | €45,000 | €55,000-65,000 including vehicle and travel; mean for engineer-grade professionals is €59,500 loaded | 1.2x to 1.45x |
| Subsidy per hectare | €111.06 for ten years | needs medium slope and the multi-year top-up every year; flat groves get about 36% less, steep ones about 35% more; tramo 2 is at the 70% floor; the rate has fallen about 1.5% a year since 2024; amounts are provisional and reset each year; the plan ends in 2027 | downside 20-40% |
| Hardware warranty reserve | 5% | at least one replacement per node in ten years until proven otherwise | small in euros |
| Certification | USD 8,000 | only a 2018 forum estimate exists; cybersecurity scope unpriced | unknown |
| Churn | none | no evidence either way | unknown |

The four numbers the pilot must measure:

1. **What the farm already claims.** Before any pitch, read the farm's last single application: which eco-regime, on how many hectares, in which slope class, with or without the top-up. This decides whether there is a fee base at all.
2. **Agronomist hours per farm**, split into the plan plus first claim and the second-year renewal. This sets both cost per farm and how many farms one agronomist can carry.
3. **Cost to sign one farm, by channel**: visits, hours and travel per signed farm, and the share of approached farms that sign, separately for co-op introductions and direct approaches.
4. **Extra subsidy actually paid per farm**, in euros, compared with what the farm claimed the year before. Record node survival at 12 months alongside it.

## 7. Wider EU and UK

- **EU.** The only comparable priced services found are carbon programmes: Soil Capital in France and Belgium (30% share plus €600 and €3/ha/yr, verified) and Agreena (15% of credits plus 15% of the sale price if it sells, verified for its 2024 terms guide). The French CarbonAgri figure of €2,000 of consultant visits per farm every five years (single-source) is the closest published number for the cost of individual on-farm advice, and it is of the same order as this file's €750-1,800 plan estimate. On what follows 2027, the only thing confirmed here is MAPA's own summary (verified, https://www.mapa.gob.es/es/pac/reforma-pac-2028-2034): the Commission's July 2025 proposal for 2028-2034 removes the CAP's two-pillar structure, merges farm funds with cohesion funds in a single fund, and replaces national CAP Strategic Plans with National and Regional Partnership Plans. The page does not say what happens to eco-regimes and gives no adoption stage; the European Commission pages tried returned errors. So nothing found supports a ten-year eco-regime income stream at 2026 rates. See `eu-policy-durability.md`.
- **UK.** No published fee for land agents filing Sustainable Farming Incentive (SFI, England's per-hectare environmental payment) applications and no per-hectare independent agronomy fee was found. Soil Capital's UK price (£250 plus £3/ha/yr, capped at £900, verified) is the only verified UK price point. The model's UK column (100 ha at £150/ha, 12% fee) was not tested here.

## What this means for Sylva

**Verdict.** Two separate problems. First, cost: charging on the whole eco-regime payment, the per-farm economics need roughly 55 ha on medium slopes, 40 ha on steep slopes and 87 ha on flat land to cover a fully loaded cost of about €1,200 a year; they are marginal at 30-50 ha and fail for the typical 10 ha Jaen farm. Second, and more serious, fee base: most Spanish applicants already claim an eco-regime, only one is paid per hectare, and co-operatives file it free. On a farm that already claims plant cover, a fee on new money is close to zero, and a fee on the whole payment asks the farmer to pay about €1,000 a year for something that now costs €0-750. An informed critic would say Layer 1, as described, sells farmers money they already have. FEGA's 2024 figures back the critic: 223,672 growers already claimed the woody-crop eco-regime on 2.25 million ha, 10 ha and about €1,270 each on average, and the unit amount has drifted down about 1.5% a year since.

**Fee model.**

- Charge the percentage only on subsidy the farm did not already receive, and say so in the contract. Then screen on that number: accept a farm only if the new eco-regime payment Sylva can add is at least about €6,000 a year. The 20% cap then yields €1,200, which just covers the estimated loaded cost. On whole-payment terms €6,000 corresponds to about 54 ha medium slope, 39 ha steep or 87 ha flat, all with the top-up.
- Expect few farms to pass that screen on plant cover alone. Sylva needs to find where new money actually is: groves that are still tilled (about 490,000 ha, 30% of Andalusian olive area in 2024, where plant cover would be a real change of practice and the whole payment would be new), flat and medium-slope land (enrolled at 64% and 85% of plan in 2024), farms that claim no eco-regime (the 18% of applicants, likely skewed to small or part-time holders), farms missing the €25/ha top-up, parcels declared in a lower slope class than SIGPAC supports, and schemes outside the eco-regimes (regional agri-environment commitments, organic conversion, investment aid). That last group is outside this file; it is the place to look for a fee base that co-ops do not already cover.
- A minimum fee in euros cannot coexist with the 20% cap on a small farm. The floor has to be applied through screening, not through price.
- Take the lab sampling (€235 a year, a quarter of recurring revenue at 50 ha) and the sensors out of the Layer 1 cost base unless a data buyer pays for them. The eco-regime claim needs neither.
- Make the plan fee real, or cut plan time. An €800 plan fee does not cover a €750-1,800 plan. Either standardise plans by farm type so one takes a day, or charge more upfront inside the cap.
- Taper the percentage on large farms, for example 20% of the first €6,000 of new subsidy and 5-10% above it, or cap the yearly fee in euros. At 500 ha a 20% take is about €10,000 a year against a filing market priced at €0-750.

**Target customer.** Individually served farms: 50-150 ha, sloped (steep is best: the rate is about 35% higher than medium slope), woody crops, and not already claiming the plant-cover eco-regime with the multi-year top-up. That last condition is the binding one and has to be checked farm by farm; a grove that is still tilled is the clearest sign that it is met. Such farms are a minority (the average existing claimant enrols 10 ha, and a 50 ha farm is five times that). Smaller farms: only in batches through an olive-oil co-operative, with one plan template per farm type and one co-op-level contract. The co-op supplies the acquisition channel, but it is also the incumbent that files free, so the offer to a co-op has to be something it does not already do. Public schemes pay about €126 per individual advisory service in Andalucia, which shows the price level that group delivery has to approach. Andalucia's 300 ha "homogeneous zones" are pest-monitoring units and are not a ready-made unit for group plans.

**Pilot.** The first question for the January 2027 farm is what it claimed in 2026. If it already receives plant cover with the top-up, the pilot cannot demonstrate the fee model on eco-regimes and should be framed as a test of plan time and of other schemes. Cost the pilot with a time sheet from day one: every agronomist hour, every visit, every kilometre. If the farm is under 50 ha, treat it as a learning case, not as proof of the economics. Use off-the-shelf sensors (about €510-575 per farm) for the first farms if the co-founder's node is not ready; this removes certification, whose cost is unknown, from the critical path.

## Not found or unverified

- **Uptake of the plant-cover eco-regime by olive growers alone, and in Jaen province.** Now partly answered (section 3.1): FEGA's 2024 report gives woody-crop uptake nationally and by region and slope class, but it does not split olives from almonds, vines and citrus, and it stops at regional level. The share of Jaen's olive area already enrolled is still missing; the regional paying agency holds it. No 2025 or 2026 figures by practice were found.
- **Why the tilled 30% has not joined.** No source was found on why growers on about 490,000 ha of Andalusian olives still till after four campaigns of the eco-regime. It may be water competition in rainfed groves, harvest method, or simple inertia; the answer decides whether these farms are Sylva's market or nobody's.
- **Whether the floor can be breached.** The woody-crop amounts are at the minimum the redistribution rule sets. Whether a rise in enrolled area could push them lower was not established.
- **Net benefit of the practice to the farmer.** The eco-regime payment compensates for the cost and yield risk of keeping a cover in a rainfed grove. No figure for that cost was found, so the share of the farmer's net gain that a 20% fee represents is unknown and is higher than 20%.
- **Definitive 2026 eco-regime amounts.** Only revised provisional amounts exist; the definitive ones follow after April 2027. What the tramo 1 planned amounts are, and whether tramo 1 could still be cut, was not checked.
- **What follows the 2023-2027 plan.** Only MAPA's summary of the Commission's July 2025 proposal was read (section 7); it is silent on eco-regimes. The ten-year fee figures assume 2026 rates continue; nothing found here supports that, and the rate has already fallen each year since 2024.
- **The July 2026 update to Real Decreto 1048/2022.** The BOE page shows a last update dated 8 July 2026; its content was not identified. The eco-regime articles read show no amendment after October 2025.
- **Agtech acquisition cost of USD 500-1,500 per farmer** (first draft, section 4.2). Unverified: one cited page returned HTTP 404 and the other HTTP 410, and no other source carrying the figure was found. Do not quote it.
- **Agreena subscription of €100 a month** (first draft). Unverified: not in the 2024 terms guide that could be opened, and not found elsewhere. Agreena's current fee schedule was not checked.
- **CE/RED certification cost.** No laboratory quote. The only figure is an informal 2018 forum estimate of about USD 8,000 for a gateway. A figure of £600-1,200 for a device using a pre-certified module (and £8,000-14,000 for a complex device) came from a vendor blog that could not be identified or checked: unverified. Whether the EN 18031 cybersecurity standards apply to a node that only talks to a local hub was not confirmed.
- **Dragino sensor at €84** (first draft's lower bound). Not seen in any listing; the lowest price seen was €92.60 excluding VAT.
- **Private-agent filing price below €450.** The first draft's "€150-600" had no visible source. The €450-750 range itself rests on one marketplace seen through a search summary.
- **Freelance day or hour rates for agronomists in Spain.** Nothing published; professional colleges do not publish fee scales. The model's €450 a day is untested. Three quotes from freelancers in Jaen would settle it.
- **Hours needed for a transition plan and for a yearly eco-regime claim.** No benchmark exists. The 3-4 days used here is this file's estimate, and every cost range in section 5 depends on it.
- **Measured customer-acquisition cost and conversion rates** for any farm-advisory or agtech firm in Spain or the EU, and any co-op versus direct comparison.
- **2025 or 2026 salary tables for the engineering collective agreement.** The 2024 tables are the latest found; neither reviewer searched further.
- **Employer MEI rate for the general scheme and accident-cover (AT/EP) rate for an agronomist.** The 0.75% MEI share was seen on the Seguridad Social page only for other schemes; the ministerial order (Orden PJC/297/2026) was not opened.
- **MAPA fertiliser-plan cost report** (€2-5/ha rainfed, €10-15/ha irrigated for woody crops; field training day plus remote support €300/yr): unverified. Seen only in a search summary; the document URL returned 404 (https://servicio.mapa.gob.es/en/pac/pac-2023-2027/informe-coste-de-la-elaboracion-de-planes-de-fertilizacion-hacia-un-mejor-uso-de-los-fertilizantes_tcm38-626881.pdf). Removed from the comparison table.
- **CarbonAgri €2,000 per farm every five years**: single-source, seen via a search summary; not opened by either reviewer.
- **Annual failure rate of low-cost soil nodes**: no quantified source.
- **Assembly cost at 1,000 units and injection-mould tooling**: not researched beyond the model's own notes.
- **UK**: land-agent fees for SFI applications and independent agronomy fees per hectare were not found.
- **Olive farms by size band** (how many exceed 50 ha, in Jaen and nationally): not found here.
- **Lab price per soil sample** (€35 in the model) was not checked against a price list.
- **Limits of the review.** The web-search allowance was exhausted before the counter-evidence search began, in both review passes, so that search was limited to opening known primary pages directly (FEGA, BOE, INE, Seguridad Social, La Moncloa, MAPA, Soil Capital) and following their links. Trade press, court cases, critics' articles and competitor announcements after mid-2026 were not searched. FEGA's 2024 eco-regime report and MAPA's olive survey document were read as text extracted earlier in this run, not re-opened.
