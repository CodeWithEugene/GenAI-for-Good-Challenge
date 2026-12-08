# Data folder

The challenge data is not in git. Each teammate downloads it from Zindi with their own account and puts it here. Only this guide is tracked. Everything else in `2.data` is ignored, because the files are large (1.6 GB once extracted, four files over GitHub's 100 MB limit) and every source keeps its own licence.

## 1. Download the seven files

1. Sign in to Zindi and join the competition (accept the rules if asked).
2. Open the data page at `zindi.world/competitions/GenAI-for-Good-Challenge/data`.
3. Download every file into this folder.

| File | Bytes | What it is |
| --- | --- | --- |
| `Train.csv` | 9,950 | 9 development questions with reference answers and evidence |
| `Test.csv` | 394,559 | 600 Test questions with Context and source IDs, no answers |
| `SampleSubmission.md` | 72,013 | The required Markdown submission format |
| `StarterNotebook.ipynb` | 43,415 | Zindi's walkthrough and baseline |
| `SourceManifest.csv` | 124,764 | Every source file with its licence, attribution and SHA-256 |
| `AllowedDatasets.csv` | 32,414 | Approved datasets and whether each is training or inference only |
| `SRC_535ab8cab643__3dbag_page_a.json` | 458,716,627 | All source documents, tables and maps |

The last file is a ZIP archive despite its `.json` name. Zindi may add rows to `AllowedDatasets.csv` over time, so download it again before relying on a new dataset.

## 2. Extract the sources

From the repo root.

```bash
cd 2.data && unzip -q -n SRC_535ab8cab643__3dbag_page_a.json && cd ..
```

That creates `2.data/sources` with 188 files, about 1.2 GB. You can delete the archive afterwards if you need the space.

## 3. Check the files

This compares every extracted file with the byte count and SHA-256 recorded in the manifest.

```bash
python3 -c "
import csv, hashlib, os
os.chdir('2.data'); bad = 0
rows = list(csv.DictReader(open('SourceManifest.csv')))
for r in rows:
    p = r['File'] if os.path.exists(r['File']) else os.path.join('sources', os.path.basename(r['File']))
    ok = os.path.exists(p) and os.path.getsize(p) == int(r['Bytes']) and hashlib.sha256(open(p, 'rb').read()).hexdigest() == r['SHA256']
    bad += not ok
    if not ok: print('PROBLEM', r['File'])
print(len(rows), 'sources checked,', bad, 'problems')
"
```

The expected result is `188 sources checked, 0 problems`. This passed on 8 December 2026.

## What the folder should look like

```text
2.data/
  README.md                 this guide (tracked)
  Train.csv
  Test.csv
  SampleSubmission.md
  StarterNotebook.ipynb
  SourceManifest.csv
  AllowedDatasets.csv
  SRC_535ab8cab643__3dbag_page_a.json   optional once extracted
  sources/                  188 files
```

The pipeline finds the data through `MQA_DATA_DIR`. It defaults to this folder, so you only set it when the data lives elsewhere, as in molab (`/marimo/repo/2.data`).

## In molab

The notebook's `setup_data()` cell does not use Zindi. It rebuilds this folder from the private `marimo-data` branch of this repo, which holds the same files with the archive split into parts under 100 MB, and checks the archive's SHA-256. The sandbox needs the read only deploy key described in `3.models/README.md`.

## Rules for this data

- Never commit anything from this folder except this guide. Check `git status` before every commit.
- Test questions and Test sources are inference only. Never train, tune or distil a model on them.
- Never edit a downloaded file in place. Put derived files (OCR caches, indexes, parsed tables) in `outputs/` or another ignored folder.
- Each source has its own licence and attribution in `SourceManifest.csv`. Do not share the files outside the team.
- Zindi's download links carry your personal session token. Never paste them into chat, issues, code or docs.
