"""Rewrite the teammate's all-in-one marimo notebook so every staged file carries the merged v10 source.

usage: python -I make_v10.py <notebook.py> <merged source dir> <out.py> [run name, default run_v10]
"""
import ast
import hashlib
import pathlib
import re
import sys

nb_path, src_dir, out_path = map(pathlib.Path, sys.argv[1:4])
run_name = sys.argv[4] if len(sys.argv) > 4 else "run_v10"
text = nb_path.read_text(encoding="utf-8")
lines = text.splitlines(keepends=True)
starts = [0]
for ln in lines:
    starts.append(starts[-1] + len(ln))


def off(lineno, col):  # ast positions -> string offset (col is in utf-8 bytes)
    return starts[lineno - 1] + len(lines[lineno - 1].encode("utf-8")[:col].decode("utf-8"))


def literal(content):
    """Raw triple-quoted literal as it must appear in a marimo cell body (indented 4; marimo dedents it)."""
    assert "'''" not in content and not content.endswith("\\")
    body = "".join(("    " + l if l.strip() else l) if i else l
                   for i, l in enumerate(content.splitlines(keepends=True)))
    if body.endswith("\n"):  # the closing quotes sit indented on their own line, as marimo writes them
        body += "    "
    return "r'''" + body + "'''"


def var(rel):
    return "staged_" + re.sub(r"[^A-Za-z0-9]", "_", rel)


tree = ast.parse(text)
edits, staged = [], set()
for node in ast.walk(tree):
    if isinstance(node, ast.Call) and getattr(node.func, "id", "") == "stage_file" and len(node.args) == 3:
        rel = node.args[1].value
        staged.add(rel)
        new = (src_dir / rel).read_text(encoding="utf-8")
        a = node.args[2]
        edits.append((off(a.lineno, a.col_offset), off(a.end_lineno, a.end_col_offset), literal(new)))

all_files = sorted(str(p.relative_to(src_dir)) for p in src_dir.rglob("*") if p.is_file())
extra = [r for r in all_files if r not in staged]
print("restaged", len(staged), "new", extra)

# new stage cells go right before the fingerprint-table markdown cell
anchor = text.index("## 🔏 Stage 2 · Fingerprint table")
cell_start = text.rindex("@app.cell", 0, anchor)
new_cells = "".join(
    f"@app.cell\ndef _(SCRIPTS, stage_file):\n    # file: {r}  (added for {run_name})\n"
    f"    {var(r)} = stage_file(SCRIPTS, \"{r}\", {literal((src_dir / r).read_text(encoding='utf-8'))})\n"
    f"    return ({var(r)},)\n\n\n" for r in extra)
edits.append((cell_start, cell_start, new_cells))

out = text
for a, b, rep in sorted(edits, key=lambda e: e[0], reverse=True):
    out = out[:a] + rep + out[b:]

# fingerprint table: every file at its merged hash
sha = {r: hashlib.sha256((src_dir / r).read_text(encoding="utf-8").encode("utf-8")).hexdigest() for r in all_files}
m = re.search(r"PIPELINE_SHA256 = \{\n(.*?)\n    \}", out, re.S)
table = "\n".join(f'        "{r}":{" " * max(1, 50 - len(r))}"{h}",' for r, h in sorted(sha.items()))
out = out[:m.start(1)] + table + out[m.end(1):]

# gate cell: add the new variables as parameters and STAGED entries
g = out.index("    STAGED = {")
gate_def = out.rindex("def _(\n", 0, g)
for r in extra:
    out = out[:gate_def + len("def _(\n")] + f"    {var(r)},\n" + out[gate_def + len("def _(\n"):]
    g = out.index("    STAGED = {")
    out = out[:g + len("    STAGED = {\n")] + f'        "{r}": {var(r)},\n' + out[g + len("    STAGED = {\n"):]

# data shipped by git (no token): skip the Zindi listing when the dataset files are already in place
old = ('    assert AUTH_TOKEN, "AUTH_TOKEN is empty: export ZINDI_AUTH_TOKEN or paste your Zindi session token in the settings cell"\n'
       '    _listed = zindi_files()\n')
new = ('    _have = all((DATA_DIR / _f).exists() for _f in ("Test.csv", "Train.csv", "SourceManifest.csv"))\n'
       '    assert AUTH_TOKEN or _have, "AUTH_TOKEN is empty: export ZINDI_AUTH_TOKEN or paste your Zindi session token in the settings cell"\n'
       '    _listed = zindi_files() if AUTH_TOKEN else []\n'
       '    if not AUTH_TOKEN:\n'
       '        print("no token: using the dataset already in %s" % DATA_DIR)\n')
assert out.count(old) == 1
out = out.replace(old, new)
assert out.count('RUN = "run_final"') == 1
out = out.replace('RUN = "run_final"', f'RUN = "{run_name}"')

out_path.write_text(out, encoding="utf-8")
ast.parse(out)
print("wrote", out_path, len(out.encode()), "bytes")
