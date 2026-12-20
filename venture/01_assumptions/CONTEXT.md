# 01_assumptions - what must be true

One job: hold one file per assumption Sylva depends on, each with its current status.

## Inputs
- Reference (every run): `../_shared/sylva-brief.md`
- Reference (every run): `../_templates/assumption.md`
- Working (when evidence arrives): the matching file in `../02_research/output/`

Do NOT load: the deck, the spreadsheet, or research files for other assumptions.

## Process
1. A new assumption is a copy of `../_templates/assumption.md`, named `aNN-short-slug.md`, next number in sequence.
2. Write it as one sentence that could turn out false.
3. When research or an interview bears on it, fill in **Finding**, set `evidence:` to the file's path, and change `status:`.

## Outputs
- `aNN-short-slug.md` in this folder (a shelf, so no `output/` subfolder).

`status:` is one of `untested`, `supported`, `weakened`, `refuted`. `supported` needs a primary source or a real farmer; desk research alone cannot move `a05-farmers-will-pay.md` past `untested`.

## Check
A founder reads every file marked `kill_risk: high` and confirms the status matches the evidence linked.
