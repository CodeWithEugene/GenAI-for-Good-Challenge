# Solution

## Design in one paragraph

Deterministic tools do the reading and the arithmetic; one small model only writes the answer. For each question, a source-family toolkit (`5.scripts/mqa/families/<family>.py`) reads the native files, works out what the question asks, computes it, and records three things: facts (computed results stated as complete sentences, already rounded the way the Context asks), source notes (definitions, scope limits and caveats quoted from guides, metadata and dictionaries), and evidence locators (file, sheet and cell, page, record key, feature or IFC entity). Where the toolkit recognises the question, it also composes the final answer from those facts (`R.answer()`), so figures reach the submission exactly as computed; on 21 November this covered 592 of 600 Test questions. For the rest, Qwen3.5-2B reads the question, the Context and the rendered retrieval, optionally writes a short arithmetic program for question-defined formulas, and writes a 1 to 4 sentence answer plus the evidence tags it relies on; several sampled candidates are scored by code and the best kept. The submission writer turns evidence back into `SOURCE_ID | locator | supported claim` lines.

## Why this design

1. First place sits near 0.97 (see `research.md`). That needs almost every answer element exactly right. A 2B model cannot reliably count, aggregate, project coordinates or spot a source caveat, so those jobs go to code.
2. The staff ruling of 13 November allows reusable readers, calculators and retrieval tools built after inspecting Test sources and questions, as long as answers are derived from the sources at run time. It forbids hard-coded answers and Test ID lookups. The toolkits follow that strictly (see "Rule compliance").
3. Organisers will rerun on fresh cases, possibly other records of the same datasets. Every analysis is parameterised by values parsed from the question and Context, and every family has a fallback overview for wording it does not recognise.

## Pipeline

```text
Test.csv row ──> families.find(q) ──> <family>.retrieve(q, Sources, Retrieval)    deterministic, no model
                                         │
                                         ▼
                          FACTS / SOURCE NOTES / EVIDENCE TAGS (rendered text)
                                         │
                                         ▼
            agent.run: calc call (thinking) ─> run program in a sandbox ─> up to 2 repair calls
                       answer call (thinking) ─> no-thinking fallback if no usable answer
                                         │
                                         ▼
                 run_pipeline.py submit: answer + evidence tags -> SampleSubmission format
```

| Stage | File | Runs where |
| --- | --- | --- |
| Retrieval for all questions | `5.scripts/run_pipeline.py tasks` | molab notebook, CPU, Python 3.13 venv `/marimo/rvenv` |
| Model stage | `5.scripts/run_gpu.py` (vLLM 0.34.0) | molab notebook, GPU, Python 3.12 venv `/marimo/venv` |
| Submission writer and validator | `5.scripts/run_pipeline.py submit` | molab notebook |

## Model and budget

| Item | Value |
| --- | --- |
| Model | Qwen/Qwen3.5-2B, revision `15852e8c16360a2fea060d615a32b45270f8a8fc`, 2,274,069,824 total parameters, Apache 2.0 |
| Precision | bf16, no quantisation |
| Decoding | temperature 0, seed 0 |
| Calls per question | calc 1, repair at most 2, answer 1, fallback at most 1: at most 5 of the 15 allowed |
| Generated tokens per question | caps of 2,500 + 2 × 2,500 + 3,000 + 1,500 = 12,000; `agent.run` refuses any call that could pass 12,000 and asserts the ledger |
| GPU memory | vLLM pool capped at 20 GB with `--gpu-mem-gb 20`; the model uses about 3.6 GB of weights |

Each result row carries its own ledger (`calls`, `tokens`, and the text of every call), and the run manifest records the maxima over all questions.

## Toolkits

There are 30 family toolkits, one per source family listed in `problem.md`, plus `generic.py` as a last resort. Each has unit tests in `5.scripts/tests/` that run on the real source files. On 21 November 2026 in the notebook, 162 of 163 tests passed; the failing one is a tombstone OCR key test.

Common techniques:

1. Spreadsheets: stored and displayed values are both read, because Contexts differ on which to use. ODS through odfpy, XLSX through openpyxl.
2. Spatial: shapely and pyproj, always with an explicit CRS and `always_xy=True`; raster selection by pixel centre unless a guide says otherwise; geodesic areas for geographic rasters.
3. Documents: pdfplumber, pypdf and pymupdf for text layers, tesseract for scanned pages and images, with OCR cached on disk by file hash.
4. Formats compared with each other (CSV v GeoPackage v GML, XLSX v ODS, two NeTEx snapshots) are read independently and joined on their identifiers, never by row position.
5. Caveats are quoted from the supplied guides at run time with a locator, so the answer can cite them.

## Rule compliance

1. No question ID or case ID appears in any toolkit. No answer value is written as a literal. Parameters (IDs, years, thresholds, prices, budgets, radii) are parsed from the question and Context text.
2. No model is trained or adapted. The only generative model is Qwen3.5-2B at inference time.
3. Test data is used only for parsing, indexing, retrieval, spatial analysis and calculation.
4. All packages are open source. System packages: `tesseract-ocr`, `poppler-utils`.

## Known limits

1. Keyword routing inside a family can send an unusually worded fresh question to the wrong analysis; the overview fallback keeps it from failing outright.
2. The tombstone family depends on OCR of hand lettering on scanned fire-insurance maps, and some small labels read wrongly.
3. Where a reference answer could reasonably justify a verdict in more than one way, the retrieval carries every grounded reason; the model may pick a different one from the reference.
