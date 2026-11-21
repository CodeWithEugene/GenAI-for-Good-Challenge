"""GPU stage: answer every task in tasks.jsonl with the one declared generative model, via vLLM.

    python run_gpu.py --tasks tasks.jsonl --out results.jsonl --model /path/to/Qwen3.5-2B

Deterministic decoding (temperature 0, fixed seed). Writes results.jsonl and run_manifest.json
with the per-question call and token ledger.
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
    p.add_argument("--revision", default="")
    p.add_argument("--gpu-mem-gb", type=float, default=20.0)
    p.add_argument("--max-model-len", type=int, default=24_000)
    p.add_argument("--no-think", action="store_true")
    args = p.parse_args()

    import torch
    import vllm
    from vllm import LLM, SamplingParams

    tasks = [json.loads(line) for line in open(args.tasks, encoding="utf-8")]
    frac = min(0.95, args.gpu_mem_gb / (torch.cuda.get_device_properties(0).total_memory / 2**30))
    llm = LLM(model=args.model, max_model_len=args.max_model_len, gpu_memory_utilization=frac, seed=0,
              limit_mm_per_prompt={"image": 0, "video": 0})
    tok = llm.get_tokenizer()

    def generate(conversations, max_tokens, think, temperature=0.0, seed=0):
        if not conversations:
            return []
        think = think and not args.no_think
        if think:  # Qwen's recommended thinking-mode sampling; greedy decoding loops in thinking mode
            sp = SamplingParams(temperature=0.6, top_p=0.95, top_k=20, presence_penalty=1.5, max_tokens=max_tokens, seed=0)
        elif temperature > 0:  # answer candidates; fixed seed keeps the run reproducible
            sp = SamplingParams(temperature=temperature, top_p=0.9, max_tokens=max_tokens, seed=seed)
        else:
            sp = SamplingParams(temperature=0.0, max_tokens=max_tokens, seed=0)
        outs = llm.chat(conversations, sp, use_tqdm=True, chat_template_kwargs={"enable_thinking": think})
        return [(o.outputs[0].text, len(o.outputs[0].token_ids)) for o in outs]

    t0 = time.time()
    results = agent.run(tasks, generate)
    with open(args.out, "w", encoding="utf-8") as f:
        for r in results:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    manifest = {
        "model": args.model, "revision": args.revision, "vllm": vllm.__version__, "torch": torch.__version__,
        "think": not args.no_think, "revise": agent.REVISE, "samples": agent.SAMPLES, "revise_passes": agent.REVISE_PASSES, "seed": 0, "temperature": 0.0, "questions": len(results),
        "max_calls": max(r["calls"] for r in results), "max_tokens": max(r["tokens"] for r in results),
        "total_tokens": sum(r["tokens"] for r in results), "seconds": round(time.time() - t0, 1),
        "vocab": len(tok), "peak_gpu_gb": round(torch.cuda.max_memory_allocated() / 2**30, 2),
    }
    json.dump(manifest, open(os.path.splitext(args.out)[0] + ".manifest.json", "w"), indent=1)
    print(json.dumps(manifest))


if __name__ == "__main__":
    main()
