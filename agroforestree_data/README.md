# agroforestree_data - sources for the species database

This folder holds what `data/species_db.json` was built from. The app never reads this folder; it reads only `data/species_db.json`.

| File | What it is | In git |
|---|---|---|
| `species_index.json` | the species list, each with the URL of its AgroForestree PDF profile | yes |
| `download_log.json` | which PDFs were downloaded | yes |
| `pdfs/` | the 609 downloaded PDF profiles, about 205 MB | no (ignored; re-downloadable from the URLs in `species_index.json`) |
| `keyword_index.json` | a keyword index nothing currently reads | no (ignored) |

## Rebuilding the database

The ingestion script reads each PDF, sends its text to Gemini (`gemini-3.1-flash-lite`) and writes one structured record per species.

```bash
pip install pdfplumber google-generativeai tqdm python-dotenv httpx
# put GEMINI_API_KEY=... in .env
python scripts/ingest_aft_pdfs.py
```

Defaults: `--species-index agroforestree_data/species_index.json`, `--pdf-cache agroforestree_data/pdfs`, `--output data/species_db.json`. `--start-from N` and `--batch-size N` resume a partial run; `--force` reprocesses species already in the database.

The record format is described in [AGROFORESTREE_DB.md](../AGROFORESTREE_DB.md).

## How matching scores a species

`app/services/species_match_service.py` first drops species whose soil pH range excludes the farm's, then scores the rest on soil texture, the uses requested, nitrogen fixing, and a bonus for hardy species where vegetation health is low. Rainfall ranges are returned with each match but are not yet used to filter.
