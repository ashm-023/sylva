# 03_model - the financial model

One job: keep one spreadsheet that is the home of every number Sylva quotes.

## Inputs
- Working (this run): `output/Sylva_Financial_Model_v2.xlsx`
- Working (this run): the research file that justifies the change, in `../02_research/output/`
- Reference (every run): `../_shared/sylva-brief.md`

Do NOT load: the deck. The deck copies from here, never the other way.

## Process
1. If no research file with a passing check supports the change, stop and say so.
2. Change inputs on the Model sheet; do not overwrite formulas with typed values.
3. Recalculate and confirm the 20% cap still holds for every region in the base case.
4. Append one line to `output/changes.md` (create it on the first change): date, what changed, the research file behind it, ending `unchecked`.

The workbook is edited directly; no build script exists.

## Outputs
- `Sylva_Financial_Model_v2.xlsx` -> `output/` (edited in place)
- `changes.md` -> `output/`
- `model-gaps.md` -> `output/` (proposed changes from research, awaiting a founder's decision; nothing in it is in the workbook yet)

## Check
A founder opens the workbook, confirms the sample farm still pays back, and changes the new line in `changes.md` from `unchecked` to `checked`.
