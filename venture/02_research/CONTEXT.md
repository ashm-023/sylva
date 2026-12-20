# 02_research - sourced evidence per assumption

One job: answer each research stream from primary sources and write one findings file per stream.

## Inputs
- Reference (every run): `../_shared/sylva-brief.md`
- Working (this run): the assumption file or files the stream serves, in `../01_assumptions/`

Do NOT load: the deck, or other streams' findings unless the stream's row says it builds on them.

## Streams

| File in `output/` | Question | Serves |
|---|---|---|
| `fee-legality.md` | May a private advisor charge a share of CAP payments, and who is liable on a clawback? | a01 |
| `eu-policy-durability.md` | What replaces CAP 2023-27 eco-scheme money after 2027, in Spain then the EU? | a02 |
| `uk-schemes.md` | Where do SFI and the devolved schemes stand? | a03 |
| `incumbents.md` | Who files PAC applications today, and at what price? | a04 |
| `spain-rates.md` | Eco-regime rates and rules by farm type, with year-to-year changes | a06, a07 |
| `farm-profile-ranking.md` | Which farm types rank best on subsidy per hectare, feasibility, farm size and count? Builds on `spain-rates.md`. | a06 |
| `olive-vineyard-profiles.md` | Worked profiles for the two crops the first pilot farm may grow. Builds on `spain-rates.md`. | a06, a07 |
| `soil-data-buyers.md` | Who pays for soil data, and how much? | a08 |
| `unit-economics.md` | Do acquisition cost, agronomist time and sensor cost fit inside the fee? | a09 |

Two files sit across the streams: `output/summary.md` (the one document to read first, written after all streams pass) and `output/farmer-interview-script.md` (the questions for the farmer conversations that test a04 and a05).

## Process
1. If the stream's assumption file is missing, stop and say which.
2. Answer from primary sources first: EU regulations, Spain's PEPAC, FEGA and the BOE, DEFRA. Give a URL and access date for every figure, rule and date.
3. Mark each claim `verified`, `single-source` or `unverified`. Never round an unverified figure into a verified one.
4. Order of depth: Spain, then the wider EU, then the UK.

## Outputs
- `{stream}.md` -> `output/`

## Check
An independent reviewer tries to refute each load-bearing claim against its source and writes `output/{stream}.check.md`, first line `pass` or `fail: <why>`.
