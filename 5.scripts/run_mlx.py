"""Local development stage on Apple silicon: same agent loop as run_gpu.py, with mlx-lm.

    python 5.scripts/run_mlx.py --tasks tasks.jsonl --out results.jsonl --model 3.models/mlx-4bit

Development only. Quantised MLX weights do not reproduce the vLLM bf16 run token for token,
so a submission must come from run_gpu.py.
"""
import argparse
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mqa import agent  # noqa: E402


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--tasks", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--model", required=True)
    p.add_argument("--no-think", action="store_true")
    p.add_argument("--batch", type=int, default=8)
    args = p.parse_args()

    from mlx_lm import batch_generate, load
    from mlx_lm.sample_utils import make_sampler

    model, tok = load(args.model)
    sampler = make_sampler(temp=0.0)
    tasks = [json.loads(line) for line in open(args.tasks, encoding="utf-8")]

    def generate(conversations, max_tokens, think):
        think = think and not args.no_think
        prompts = [tok.apply_chat_template(c, add_generation_prompt=True, enable_thinking=think) for c in conversations]
        out = []
        order = sorted(range(len(prompts)), key=lambda i: len(prompts[i]))  # similar lengths batch well
        res = {}
        for k in range(0, len(order), args.batch):
            idx = order[k:k + args.batch]
            r = batch_generate(model, tok, [prompts[i] for i in idx], max_tokens=max_tokens, sampler=sampler)
            for i, text in zip(idx, r.texts):
                res[i] = (text, len(tok.encode(text, add_special_tokens=False)))
            print(f"  {min(k + args.batch, len(order))}/{len(order)}", file=sys.stderr, flush=True)
        for i in range(len(prompts)):
            out.append(res[i])
        return out

    t0 = time.time()
    results = agent.run(tasks, generate)
    with open(args.out, "w", encoding="utf-8") as f:
        for r in results:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(json.dumps({"questions": len(results), "seconds": round(time.time() - t0, 1),
                      "max_calls": max(r["calls"] for r in results), "max_tokens": max(r["tokens"] for r in results),
                      "total_tokens": sum(r["tokens"] for r in results)}))


if __name__ == "__main__":
    main()
