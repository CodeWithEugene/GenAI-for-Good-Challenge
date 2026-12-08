# Models folder

This folder holds the molab notebook that runs our pipeline (`notebook.py`) and the guide below for getting the model weights and the secrets you need. The weights themselves are never committed. They are 4.6 GB and anyone can download the exact copy we use from Hugging Face.

The pipeline code the notebook runs lives in `5.scripts`. The notebook clones it from the `wip-marimo` branch, so push your changes there too (or point the notebook's `sync()` cell at `main`). See `1.docs/models.md` for the approaches and scores.

## The model

| Item | Value |
| --- | --- |
| Model | `Qwen/Qwen3.5-2B` |
| Revision | `15852e8c16360a2fea060d615a32b45270f8a8fc` (always pin this, so our runs stay reproducible) |
| Size | 4,571,274,023 bytes in 13 files, one 4.5 GB safetensors file |
| Parameters | 2,274,069,824, under the 3 billion limit |
| Licence | Apache 2.0 |
| Runtime | vLLM 0.34.0 in a Python 3.12 venv, bf16, no quantisation |

## Getting the weights

### Recommended. In the molab notebook

The notebook's setup cell already does this, so you normally do nothing. It downloads the pinned revision into `/marimo/models/Qwen3.5-2B` inside the sandbox.

```bash
CLEAN="env -i PATH=/usr/local/bin:/usr/bin:/bin HOME=/root HF_HOME=/marimo/hf"
$CLEAN uv venv /marimo/venv --python 3.12
$CLEAN uv pip install --python /marimo/venv/bin/python vllm==0.34.0 pillow huggingface_hub
$CLEAN /marimo/venv/bin/hf download Qwen/Qwen3.5-2B --revision 15852e8c16360a2fea060d615a32b45270f8a8fc --local-dir /marimo/models/Qwen3.5-2B
```

molab recycles sandboxes now and then, which deletes the weights. Run the setup cell again and check `/marimo/logs/setup.log` ends with `EXIT=0`.

### Only if you need them on your own machine

You need an NVIDIA GPU with at least 8 GB of memory to run the bf16 model with vLLM. The organisers' review machine is an RTX 4090 with 24 GB, which is why every run passes `--gpu-mem-gb 20`.

```bash
pip install -U huggingface_hub
```

```bash
hf download Qwen/Qwen3.5-2B --revision 15852e8c16360a2fea060d615a32b45270f8a8fc --local-dir 3.models/Qwen3.5-2B
```

`*.safetensors` files are in `.gitignore`, so the weights stay out of git even inside this folder. If the `hf` CLI stalls on the large file, run it again, it resumes where it stopped.

## Python environments

There are two, because vLLM and the retrieval packages want different Python versions.

| Venv | Python | Installs from | Used by |
| --- | --- | --- | --- |
| `/marimo/rvenv` | 3.13 | `5.scripts/requirements.txt` plus `tesseract-ocr` and `poppler-utils` | `run_pipeline.py` (retrieval, submit, show) and the tests |
| `/marimo/venv` | 3.12 | `5.scripts/requirements-gpu.txt` | `run_gpu.py` |

In molab, run the notebook's setup cell for `/marimo/venv`, call `sync()` to clone the repo, then run the `rsetup` cell for `/marimo/rvenv`. Logs end with `EXIT=0` in `/marimo/logs/setup.log` and `/marimo/logs/rsetup.log`.

Only some versions in `requirements.txt` are pinned, because a sandbox recycle deleted the rest before they were recorded. After the next `rsetup`, copy the exact versions from `/marimo/logs/rvenv-freeze.txt` into `requirements.txt` and commit it.

On your own machine the same files work.

```bash
python3.13 -m venv .venv && .venv/bin/pip install -r 5.scripts/requirements.txt
```

```bash
.venv/bin/python -m pytest 5.scripts/tests
```

### Mac development copy

`5.scripts/run_mlx.py` runs the same agent loop on Apple silicon with `mlx-community/Qwen3.5-2B-4bit` in `3.models/mlx-4bit`. Use it only to try prompts and toolkits. Its 4 bit output does not match the bf16 run, so never submit a file made with it.

## Secrets and accounts

The pipeline code itself reads no secrets. You only need these accounts and keys to get data in and results out. Keep every one of them out of git, out of notebook outputs and out of screenshots.

| What | Who needs it | Where it lives | Notes |
| --- | --- | --- | --- |
| Zindi account | Everyone on the team | Your browser | Needed to download the data, see submissions and submit. Each person uses their own account. Never share a login, the rules forbid it |
| marimo molab account | Anyone who runs the GPU notebook | Your browser | Ask Eugene to share the notebook, or duplicate it into your own account |
| molab session URL | Nobody else | Your browser only | The notebook editor URL carries a session token. Treat it like a password and never paste it in chat, issues or scripts |
| GitHub read key (`/marimo/.ssh/deploy`) | Each molab sandbox | Inside the sandbox, never in the repo | Lets the notebook clone `wip-marimo` and `marimo-data`. Add it as a read only deploy key on the repo |
| GitHub write key (`/marimo/.ssh/deploy_rw`) | Each molab sandbox that pushes results | Inside the sandbox, never in the repo | Lets the notebook push run logs to the `marimo-results` branch. Add it as a deploy key with write access |
| Hugging Face token (`HF_TOKEN`) | Optional | `.env` on your machine or molab Secrets | Not needed because Qwen3.5-2B is public. It only raises download rate limits |

### Creating the sandbox deploy keys

A recycled sandbox loses its keys, so you may need to do this more than once. Run it in a notebook cell, then add each public key under the repo's Settings, Deploy keys. Only a repo admin can add deploy keys, so ask Eugene if you are not one.

```bash
mkdir -p /marimo/.ssh && ssh-keygen -t ed25519 -N '' -f /marimo/.ssh/deploy -C molab-read && ssh-keygen -t ed25519 -N '' -f /marimo/.ssh/deploy_rw -C molab-write && cat /marimo/.ssh/deploy.pub /marimo/.ssh/deploy_rw.pub
```

Print only the `.pub` files. Never print or upload the private key files.

### Local `.env`

If you keep anything on your machine, put it in `.env` at the repo root. Git already ignores that file.

```bash
HF_TOKEN=
```

## Settings that are not secret

These environment variables change how the pipeline runs. They are safe to share and should be recorded with every run.

| Variable | What it does | Value in run 16 |
| --- | --- | --- |
| `MQA_DATA_DIR` | Folder holding the Zindi files and `sources` | `/marimo/repo/2.data` in molab, `2.data` locally |
| `MQA_SAMPLES` | Extra sampled answers scored by code | 8 |
| `MQA_REVISE` | Turns on the add only revise call | 1 |
| `MQA_REVISE_PASSES` | Number of revise passes | 1 |

## Rules to keep in mind

- Never swap in a second generative model for OCR, reranking or anything else.
- Never train or tune on Test questions or Test sources.
- Keep the revision pinned. A new revision is a new model as far as reproducibility is concerned.
