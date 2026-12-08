import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", auto_download=["html"])


@app.cell
def _():
    return


@app.cell
def _():
    import subprocess
    sh = lambda c, t=600: print(subprocess.run(c, shell=True, capture_output=True, text=True, timeout=t).stdout[-6000:] + subprocess.run('true', shell=True, capture_output=True, text=True).stderr)
    def shx(c, t=600):
        r = subprocess.run(c, shell=True, capture_output=True, text=True, timeout=t)
        return (r.stdout + r.stderr)[-6000:]
    print(shx('nvidia-smi --query-gpu=name,memory.total,memory.used,driver_version --format=csv; df -h /marimo 2>&1 | tail -2; python --version; which uv; nproc; free -g | head -2; ls /marimo'))
    return shx, subprocess


@app.cell
def _(shx, subprocess):
    import os
    os.makedirs('/marimo/logs', exist_ok=True); os.makedirs('/marimo/inbox', exist_ok=True)
    CLEAN = "env -i PATH=/usr/local/bin:/usr/bin:/bin HOME=/root HF_HOME=/marimo/hf "
    def bg(name, cmd):
        log = f'/marimo/logs/{name}.log'
        if os.path.exists(log):
            return 'already started: ' + name
        subprocess.Popen(f'( {cmd} ) > {log} 2>&1; echo EXIT=$? >> {log}', shell=True, start_new_session=True)
        return 'started ' + name
    def tail(name, n=15):
        return shx(f'tail -n {n} /marimo/logs/{name}.log')
    print(bg('setup', CLEAN + "uv venv /marimo/venv --python 3.12 && " + CLEAN + "uv pip install --python /marimo/venv/bin/python vllm==0.34.0 pillow huggingface_hub && " + CLEAN + "/marimo/venv/bin/hf download Qwen/Qwen3.5-2B --revision 15852e8c16360a2fea060d615a32b45270f8a8fc --local-dir /marimo/models/Qwen3.5-2B"))
    return CLEAN, bg, os, tail


@app.cell
def _(tail):
    print(tail('setup'))
    return


@app.cell
def _(CLEAN, bg):
    # Retrieval venv. Run sync() first so /marimo/repo exists. Commit the freeze file to pin versions.
    print(bg('rsetup', "apt-get update -qq && apt-get install -y -qq tesseract-ocr poppler-utils && "
             + CLEAN + "uv venv /marimo/rvenv --python 3.13 && "
             + CLEAN + "uv pip install --python /marimo/rvenv/bin/python -r /marimo/repo/5.scripts/requirements.txt && "
             + CLEAN + "uv pip freeze --python /marimo/rvenv/bin/python > /marimo/logs/rvenv-freeze.txt"))
    return


@app.cell
def _(mo):
    up = mo.ui.file(multiple=True, max_size=60_000_000)
    up
    return (up,)


@app.cell
def _(up):
    saved = []
    for _f in up.value:
        open('/marimo/inbox/' + _f.name, 'wb').write(_f.contents)
        saved.append((_f.name, len(_f.contents)))
    print(saved)
    return


@app.cell
def _(RES):
    print(RES.get('tomb','')[:12000])
    return


@app.cell
def _(RES, shx):
    print(sorted(k for k in RES)); print({k: RES[k][-1200:] for k in RES if k.startswith('show')}); print(shx('ls /marimo/results/show | wc -l; ls /marimo/results/show | head -40'))
    return


@app.cell
def _(push_results):
    print(push_results(['/marimo/repo/outputs/run16.jsonl', '/marimo/repo/outputs/run16.manifest.json', '/marimo/repo/outputs/submission_run16_full.md', '/marimo/repo/outputs/tasks_test.jsonl'], 'run16: v06 fix round, v06'))
    return


@app.cell
def _(CLEAN, os, shx, subprocess):
    import threading
    os.environ['GIT_SSH_COMMAND'] = 'ssh -i /marimo/.ssh/deploy -o StrictHostKeyChecking=accept-new -o UserKnownHostsFile=/marimo/.ssh/known_hosts'
    os.environ['MQA_DATA_DIR'] = '/marimo/repo/2.data'
    if not os.environ['PATH'].startswith('/marimo/rvenv/bin'):
        os.environ['PATH'] = '/marimo/rvenv/bin:' + os.environ['PATH']
    RES = {}
    def sync():
        if not os.path.exists('/marimo/repo/.git'):
            return shx('git clone -q -b wip-marimo git@github.com:CodeWithEugene/GenAI-for-Good-Challenge.git /marimo/repo && cd /marimo/repo && git log --oneline -1')
        return shx('cd /marimo/repo && git fetch -q origin wip-marimo && git reset -q --hard origin/wip-marimo && git log --oneline -1')
    def setup_data():
        d = '/marimo/repo/2.data'
        if os.path.exists(d + '/sources/SRC_022c9f4ad7d0__helsinki_graph.sqlite'):
            return 'data ready: ' + shx(f'ls {d}/sources | wc -l')
        return shx(f"""set -e
    rm -rf /marimo/datarepo
    git clone -q --depth 1 -b marimo-data git@github.com:CodeWithEugene/GenAI-for-Good-Challenge.git /marimo/datarepo
    cd /marimo/datarepo && cat SourceMaterials.zip.part_* > /marimo/SourceMaterials.zip
    echo "$(cat SourceMaterials.zip.sha256)  /marimo/SourceMaterials.zip" | sha256sum -c
    mkdir -p {d} && cp *.csv SampleSubmission.md {d}/
    cd {d} && unzip -q -o /marimo/SourceMaterials.zip && ls sources | wc -l && du -sh sources""", 1500)
    def runreq(code, limit=6000):
        open('/marimo/req.py', 'w').write(code)
        r = subprocess.run('cd /marimo/repo && timeout 1500 python /marimo/req.py', shell=True, capture_output=True, text=True, timeout=1600)
        s = r.stdout + ('\nSTDERR:\n' + r.stderr[-1500:] if r.returncode else '')
        return s[-limit:]
    def bgpy(name, fn):
        RES[name] = 'running...'
        threading.Thread(target=lambda: RES.__setitem__(name, fn()), daemon=True).start()
        return 'started ' + name
    def job(cmd, t=3000):
        r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=t, cwd='/marimo/repo')
        return (r.stdout + '\n' + r.stderr)[-5000:] + f'\nEXIT={r.returncode}'
    def gpu_run(name, tasks, extra=''):
        cmd = (CLEAN + f"/marimo/venv/bin/python /marimo/repo/5.scripts/run_gpu.py --tasks /marimo/repo/outputs/{tasks} "
               f"--out /marimo/repo/outputs/{name}.jsonl --model /marimo/models/Qwen3.5-2B "
               f"--revision 15852e8c16360a2fea060d615a32b45270f8a8fc --gpu-mem-gb 20 {extra} > /marimo/logs/{name}.log 2>&1")
        return bgpy(name, lambda: job(cmd, 7200))
    def load_expected():
        import re, glob
        shx('cd /marimo/datarepo && git fetch -q --depth 1 origin marimo-data && git reset -q --hard origin/marimo-data')
        exp, cur = {}, None
        pat = re.compile(r'^[\s#*|>-]*\**\s*([0-9a-f]{8})(?:-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})?\b')
        for p in glob.glob('/marimo/datarepo/expected/*.md'):
            for line in open(p):
                m = pat.match(line)
                if m:
                    cur = m.group(1); exp[cur] = line[m.end():]
                elif line.startswith('#'):
                    cur = None
                elif cur:
                    exp[cur] += ' ' + line
        return {k: re.sub(r'\s+', ' ', re.sub(r'^[\s*:|)(.-]+', '', v)).strip() for k, v in exp.items()}
    def review(run, family=None, limit=12000, only_bad=False):
        import json
        tasks = {json.loads(l)['id']: json.loads(l) for l in open('/marimo/repo/outputs/tasks_all.jsonl')}
        res = [json.loads(l) for l in open(f'/marimo/repo/outputs/{run}.jsonl')]
        exp = load_expected()
        out = []
        for r in res:
            t = tasks[r['id']]
            if family and t['family'] != family: continue
            if only_bad and r['answer'] and len(r['evidence_tags']): continue
            out.append(f"[{r['id'][:8]}] {t['family']} calls={r['calls']} tok={r['tokens']} ev={r['evidence_tags']}\nQ: {t['question'][:300]}\nA: {r['answer']}\nX: {exp.get(r['id'][:8], '(no expected)')[:500]}\n")
        s = '\n'.join(out)
        return s[:limit]
    def proxy(run, show_worst=0):
        import json, re, collections
        def nums(t):
            return {m.replace(',', '').rstrip('0').rstrip('.') if '.' in m else m.replace(',', '') for m in re.findall(r'\d[\d,]*(?:\.\d+)?', t)}
        REF = re.compile(r"cannot be (answered|calculated|determined)|not (provided|available|contain)|impossible|insufficient|do(es)? not (include|provide|contain|give)", re.I)
        tasks = {json.loads(l)['id']: json.loads(l) for l in open('/marimo/repo/outputs/tasks_all.jsonl')}
        exp = load_expected()
        fam = collections.defaultdict(list); rows = []
        for l in open(f'/marimo/repo/outputs/{run}.jsonl'):
            r = json.loads(l); e = exp.get(r['id'][:8])
            if not e: continue
            e = re.split(r'Evidence:', e)[0]
            en, an = nums(e), nums(r['answer'])
            rec = len(en & an) / len(en) if en else 1.0
            bad_refusal = bool(REF.search(r['answer'])) and not REF.search(e)
            s = rec * (0.5 if bad_refusal else 1.0)
            fam[tasks[r['id']]['family']].append(s); rows.append((s, r['id'], tasks[r['id']]['family'], r['answer'][:300], e[:300]))
        lines = [f"{f:20s} n={len(v):3d} proxy={sum(v)/len(v):.3f}" for f, v in sorted(fam.items(), key=lambda x: sum(x[1])/len(x[1]))]
        allv = [s for v in fam.values() for s in v]
        lines.append(f"OVERALL n={len(allv)} proxy={sum(allv)/len(allv):.3f}")
        for s, i, f, a, e in sorted(rows)[:show_worst]:
            lines.append(f"\n[{i[:8]}] {f} {s:.2f}\nA: {a}\nX: {e}")
        return '\n'.join(lines)
    def push_results(files, msg):
        ssh = 'ssh -i /marimo/.ssh/deploy_rw -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new -o UserKnownHostsFile=/marimo/.ssh/known_hosts'
        d = '/marimo/results'
        pre = f"export GIT_SSH_COMMAND='{ssh}'; cd {d} && "
        for f in files:
            shx(f"cp {f} {d}/")
        return shx(pre + f"git add -A && (git commit -q -m '{msg}' || true) && git push -q origin marimo-results 2>&1; git log --oneline -1")
    def gpu_run_env(name, env, extra='--no-think'):
        cmd = (CLEAN + env + f" /marimo/venv/bin/python /marimo/repo/5.scripts/run_gpu.py --tasks /marimo/repo/outputs/tasks_all.jsonl "
               f"--out /marimo/repo/outputs/{name}.jsonl --model /marimo/models/Qwen3.5-2B --revision 15852e8c16360a2fea060d615a32b45270f8a8fc "
               f"--gpu-mem-gb 20 {extra} > /marimo/logs/{name}.log 2>&1")
        return bgpy(name, lambda: job(cmd, 7200))
    def make_subs(run):
        a = job(f'python 5.scripts/run_pipeline.py submit --tasks outputs/tasks_test.jsonl --results outputs/{run}.jsonl --out outputs/submission_{run}_safe.md')
        b = job(f'python 5.scripts/run_pipeline.py submit --tasks outputs/tasks_test.jsonl --results outputs/{run}.jsonl --out outputs/submission_{run}_full.md --max-bytes 2000000')
        return a + b
    def show_drafts(family, limit=14000):
        import re as _re
        r = subprocess.run(['python', '5.scripts/run_pipeline.py', 'show', family], capture_output=True, text=True, cwd='/marimo/repo', timeout=3000)
        out = []
        for b in r.stdout.split('=' * 100):
            m = _re.search(r'^\[([0-9a-f]{8})[^\]]*\] family=(\S+) \(([\d.]+)s', b, _re.M)
            if not m: continue
            q = _re.search(r'^Q: (.*)$', b, _re.M)
            a = _re.search(r'ANSWER \(composed by the toolkit\)\n(.*?)(?:\n\n|$)', b, _re.S)
            fail = 'RETRIEVAL FAILED' in b
            out.append(f"[{m.group(1)}] {m.group(2)} {m.group(3)}s{' FAILED' if fail else ''}\nQ: {(q.group(1) if q else '')[:220]}\nDRAFT: {a.group(1).strip() if a else '(none: model fallback)'}")
            if fail: out.append(b[b.index('RETRIEVAL FAILED'):][:600])
        err = '\n'.join(l for l in r.stderr.splitlines() if 'Error' in l or 'Traceback' in l or 'WARNING' in l)[-1500:]
        s = '\n\n'.join(out) + ('\nSTDERR: ' + err if err else '')
        return s[:limit]
    def show_to_results(families):
        import concurrent.futures as cf
        os.makedirs('/marimo/results/show', exist_ok=True)
        def one(f):
            r = subprocess.run(['python', '5.scripts/run_pipeline.py', 'show', f], capture_output=True, text=True, cwd='/marimo/repo', timeout=3000)
            open(f'/marimo/results/show/{f}.txt', 'w').write(r.stdout + '\n\nSTDERR\n' + r.stderr[-4000:])
            t = subprocess.run(['python', '-m', 'pytest', '-q', '-p', 'no:cacheprovider', f'5.scripts/tests/test_{f}.py'], capture_output=True, text=True, cwd='/marimo/repo', timeout=3000)
            open(f'/marimo/results/show/{f}.tests.txt', 'w').write((t.stdout + t.stderr)[-6000:])
            return f + ': ' + str(r.stdout.count('ANSWER (composed')) + ' drafts / ' + str(r.stdout.count('family=' + f)) + ' qs; ' + (t.stdout.strip().splitlines() or ['?'])[-1]
        with cf.ThreadPoolExecutor(8) as ex:
            res = list(ex.map(one, families))
        return '\n'.join(res) + '\n' + push_results([], 'show outputs: ' + ' '.join(families))

    return RES, push_results


@app.cell
def _():
    return


@app.cell
def _():
    import marimo as mo
    dl_name = 'submission_run8.md'
    mo.download(data=open('/marimo/repo/outputs/' + dl_name, 'rb').read(), filename=dl_name, mimetype='application/octet-stream', label='Download ' + dl_name)
    return (mo,)


@app.cell
def _():
    return


@app.cell
def _():
    import sys as xsys, json as xjson, importlib as xil
    xsys.path.insert(0, '/marimo/repo/5.scripts')
    from mqa import agent as xag
    XT = {xjson.loads(l)['id']: xjson.loads(l) for l in open('/marimo/repo/outputs/tasks_all.jsonl')}
    def xnums(t): return {n.replace(',', '') for n in xag._numset(t)}
    def reselect(run, scorer, out):
        xil.reload(xag)
        rows = []
        for l in open(f'/marimo/repo/outputs/{run}.jsonl'):
            r = xjson.loads(l); t = XT[r['id']]
            cands = [xag.parse_answer(g['text'], t['tags']) for g in r['log'] if g['stage'] == 'answer' or g['stage'].startswith('sample')]
            cands = [c for c in cands if c[0]]
            if cands:
                best = max(cands, key=lambda c: scorer(c[0], t, r['calc_out']))
                r['answer'] = xag.drop_stray_verdict(best[0], t['question']); r['evidence_tags'] = best[1]
            rows.append(r)
        open(f'/marimo/repo/outputs/{out}.jsonl', 'w').write(''.join(xjson.dumps(x, ensure_ascii=False) + '\n' for x in rows))
    def score3(ans, t, calc):
        if not ans: return -1e9
        ret = xnums(t['retrieved'] + t['question'] + t['context']); cal = xnums(calc) - ret
        an = xnums(ans)
        inv = len(an - ret - cal); cov = len(an & ret)
        refusal = bool(xag._REFUSAL.search(ans)) and not xag._REFUSAL.search(t['retrieved'][:4000])
        return 2.0 * min(cov, 8) + 0.5 * min(len(an & cal), 4) - 4.0 * inv - 6.0 * refusal - 3.0 * (len(ans) < 60) + min(len(ans), 600) / 300

    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
