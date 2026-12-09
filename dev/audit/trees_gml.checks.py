import sys; sys.path.insert(0, '5.scripts')
import re
from collections import Counter
from mqa.core import Sources, load_questions
from mqa.families import trees_gml as fam
from mqa.families import _trees_gml_data as D

q0 = next(q for q in load_questions("Test") if fam.match(q))
S = Sources(q0.source_ids)
recs = D.all_records(S)
bot = {r["art_bot"] for r in recs if r.get("art_bot")}
print("CHECK 2e6b distinct art_bot / gattung:", len(bot), len({r["gattung"] for r in recs}))
print("CHECK 2e6b cultivar / spec / hybrid:", sum("'" in b or "(R)" in b for b in bot),
      sum(bool(re.search(r"\bspec\.?$", b)) for b in bot), sum(bool(re.search(r"\s[x×]\s", b)) for b in bot))
print("CHECK 2e6b labels with quote but not cultivar-looking:", [b for b in bot if "'" in b][:6])
print("CHECK d273 age disagreements vs 2026:", sum(1 for r in recs if D.year(r.get("pflanzjahr")) is not None
      and r.get("standalter") is not None and abs(r["standalter"] - (2026 - D.year(r["pflanzjahr"]))) > 1e-9))
st = D.layer_records(S, "strassenbaeume")
c, t = Counter(r["strname"] for r in st), Counter(r["strname"] for r in st if r["gattung"] == "Tilia")
el = sorted(((t[s] / n, s, t[s], n) for s, n in c.items() if n >= 10 and t[s] / n <= 0.5), reverse=True)[:3]
print("CHECK 0193 top eligible streets (share, street, k, n):", el, "null strname:", c.get(None, 0))
print("CHECK 0193 streets with n>=10 and share exactly 50%:", [s for s, n in c.items() if n >= 10 and t[s] * 2 == n])
print("CHECK 2d75 nearest points to centre (>=19 m <=21 m):", sorted(
    round(((r["x"] - recs[0]["x"]) ** 2 + (r["y"] - recs[0]["y"]) ** 2) ** .5, 4) for r in recs
    if 19 <= ((r["x"] - recs[0]["x"]) ** 2 + (r["y"] - recs[0]["y"]) ** 2) ** .5 <= 21))
print("CHECK 4283 gml vs geojson timestamps:", D.formats_summary(S, "anlagenbaeume")["GML"]["time"],
      D.formats_summary(S, "anlagenbaeume")["GeoJSON"]["time"])
fa, fs = (D.formats_summary(S, lay)["GeoPackage"] for lay in D.LAYERS)
print("CHECK d649 gpkg fid overlap / same gisid:", len(set(fa["fids"]) & set(fs["fids"])),
      sum(a["gisid"] == b["gisid"] for a in fa["gpkg_rows"] for b in fs["gpkg_rows"] if a["fid"] == b["fid"]))
print("CHECK gpkg vs gml counts:", fa["n"], fs["n"], len(D.layer_records(S, "anlagenbaeume")), len(st))
