# Running the model stage on marimo molab

Written on 21 November 2026 from the first session on this project. It adapts the workflow of the Dis-Chem project to this repository and records what no longer works.

## The notebook

| Item | Value |
| --- | --- |
| Notebook | `GenAI for Good Challenge`, `https://molab.marimo.io/notebooks/nb_UjcAXv84E8q4pb9qDsAivX` |
| Compute | 4 CPU shown in the picker (20 cores in the sandbox), 160 GB RAM, RTX Pro 6000 Blackwell with 96 GB |
| GPU driver | 595.71.05 |
| Kernel Python | 3.13.11; the model runs in a separate clean Python 3.12 venv at `/marimo/venv` |
| Model path | `/marimo/models/Qwen3.5-2B`, revision `15852e8c16360a2fea060d615a32b45270f8a8fc` |
| Logs | `/marimo/logs/<job>.log`, each ends with `EXIT=<code>` |

The review machine is an RTX 4090 with 24 GB, so every run that produces a submission passes `--gpu-mem-gb 20` to `run_gpu.py` and records peak GPU memory in its manifest. A 2B model in bf16 needs under 6 GB, so this is comfortable.

## What changed since the Dis-Chem guide: the localhost bridge is blocked

The Dis-Chem guide moved files by letting the notebook page `fetch` a local HTTP server started with `preview_start`. On 21 November 2026 the Claude desktop browser pane refuses that:

1. Any request from an external page (`*.molab.run`) to `localhost`, `127.0.0.1` or `[::1]` fails with `net::ERR_BLOCKED_BY_CLIENT`. The request never reaches the local server.
2. Pages cannot open new tabs from scripted clicks, so a local page cannot hand data to the notebook tab through `postMessage` either.

This is a deliberate browser safeguard, so the project does not try to get around it. Do not use the session token in the editor URL from a shell or script: it is a credential for the notebook.

## What works

1. **Driving the notebook.** Open the notebook, read the editor iframe `src` with the javascript tool, set `location.href` to it in the same tab, click "Take over" if shown, then define the helpers below. They vanish on reload.

```js
window.views = () => [...document.querySelectorAll('.cm-content')].map(c => c.cmTile.view);
window.setCell = (i, code) => { const v = views()[i]; v.dispatch({changes: {from: 0, to: v.state.doc.length, insert: code}}); };
window.runCell = (i) => { const v = views()[i]; v.focus(); v.contentDOM.dispatchEvent(new KeyboardEvent('keydown', {key: 'Enter', code: 'Enter', shiftKey: true, bubbles: true})); };
window.cells = () => [...document.querySelectorAll('[data-cell-id]')];
window.out = (i) => [...cells()[i].querySelectorAll('.output-area, [class*="console"]')].map(e => e.innerText).join('\n');
window.addCell = () => [...document.querySelectorAll('button')].find(b => /^\s*python\s*$/i.test(b.innerText)).click();
```

2. **Installing the environment** from the kernel, with a scrubbed environment so the install does not land in the kernel's own venv.

```bash
CLEAN="env -i PATH=/usr/local/bin:/usr/bin:/bin HOME=/root HF_HOME=/marimo/hf"
$CLEAN uv venv /marimo/venv --python 3.12
$CLEAN uv pip install --python /marimo/venv/bin/python vllm==0.34.0 pillow huggingface_hub
$CLEAN /marimo/venv/bin/hf download Qwen/Qwen3.5-2B --revision 15852e8c16360a2fea060d615a32b45270f8a8fc --local-dir /marimo/models/Qwen3.5-2B
```

3. **Getting files in and out: by hand.** Use the notebook's own file upload (the `mo.ui.file` widget in cell 4, or the file browser panel) to add `tasks.jsonl` and the code bundle, and the file browser's download for `results.jsonl`. This takes a person; an agent cannot press the native file picker.

## Running the model stage

```bash
# local machine: deterministic retrieval for all 600 questions
.venv/bin/python 5.scripts/run_pipeline.py tasks --split Test --out outputs/transfer/tasks.jsonl
tar czf outputs/transfer/bundle.tgz -C 5.scripts mqa/__init__.py mqa/agent.py run_gpu.py -C ../outputs/transfer tasks.jsonl

# molab, after uploading bundle.tgz to /marimo/inbox and unpacking to /marimo/run
/marimo/venv/bin/python /marimo/run/run_gpu.py --tasks /marimo/run/tasks.jsonl --out /marimo/run/results.jsonl \
    --model /marimo/models/Qwen3.5-2B --revision 15852e8c16360a2fea060d615a32b45270f8a8fc --gpu-mem-gb 20

# local machine, after downloading results.jsonl
.venv/bin/python 5.scripts/run_pipeline.py submit --tasks outputs/transfer/tasks.jsonl --results results.jsonl --out 4.submissions/submission_YYYYMMDD_vNN.md
```

Only `tasks.jsonl` (question text plus retrieved facts) and three small Python files go to the notebook. The 1.2 GB of source files stay on the local machine.

## Local development without the GPU

`5.scripts/run_mlx.py` runs the same agent loop on Apple silicon with `mlx-lm` and the `mlx-community/Qwen3.5-2B-4bit` weights in `3.models/mlx-4bit`. It is for prompt and toolkit development only. Quantised weights do not reproduce the bf16 vLLM run, so a file meant for final selection should come from `run_gpu.py`.

## Pitfalls

1. marimo refuses a cell that redefines a name another cell defines, imports included. Import each module in one cell only.
2. Names starting with an underscore are private to a cell.
3. Long javascript calls time out after 45 seconds: start long work in the background and poll.
4. The notebook URL may be visible to anyone with the link. Keep only short samples in cell outputs.
5. PyPI and Hugging Face downloads on the local machine were slow and the `hf` CLI stalled on large files. Ranged `curl` downloads in parallel worked (`outputs/pdl.sh`).
