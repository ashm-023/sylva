# 04_pitch - deck and pilot proposal

One job: turn the model's numbers into what Sylva shows a farm or a jury.

## Inputs
- Working (this run): `../03_model/output/Sylva_Financial_Model_v2.xlsx`
- Working (this run): `output/sylva-deck.html`, `output/Sylva_Pilot_Deck.pptx`
- Reference (every run): `../_shared/sylva-brief.md`

Do NOT load: research files directly. If a figure is not in the model, it does not go in the deck.

## Process
1. If the last line of `../03_model/output/changes.md` ends `unchecked`, stop.
2. The HTML deck keeps its numbers as constants at the top of its script; mirror the model there.
3. The PowerPoint is a separate build with the same content. A content change is made in both files.
4. Follow the look described in the brief.

## Outputs
- `sylva-deck.html`, `Sylva_Pilot_Deck.pptx` -> `output/` (edited in place)
- `pilot-one-pager.md` -> `output/` (when written: what the pilot must prove and what the farm is asked for)

## Check
A founder clicks through both decks side by side and confirms each headline figure matches the model.
