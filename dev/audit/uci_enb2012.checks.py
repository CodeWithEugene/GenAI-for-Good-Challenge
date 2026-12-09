import sys; sys.path.insert(0, '5.scripts')
from mqa.core import DATA, manifest
from mqa.families import _uci_enb2012_calc as C

p = str(DATA / next(r["File"] for r in manifest().values() if r["Original_File"] == "ENB2012_data.xlsx"))
recs = C.workbook(p)["recs"]
y1 = [float(r["Y1"]) for r in recs]
y2 = [float(r["Y2"]) for r in recs]
print("CHECK 3f9efa94 sum Y1:", round(sum(y1), 2), "mean", round(sum(y1) / len(y1), 2))
print("CHECK bdc783c6 Y1>Y2:", sum(a > b for a, b in zip(y1, y2)), "eq:", sum(a == b for a, b in zip(y1, y2)))
for h in ("3.5", "7"):
    s = [float(r["Y1"]) for r in recs if C.num(r["X5"]) == h]
    print(f"CHECK ab07606c X5={h} n={len(s)} mean={sum(s) / len(s):.4f}")
print("CHECK a917ea1a identity violations:", sum(float(r["X2"]) != float(r["X3"]) + 2 * float(r["X4"]) for r in recs))
print("CHECK f41b77bf pareto rows:", [r["row"] for r in C.pareto(recs)])
