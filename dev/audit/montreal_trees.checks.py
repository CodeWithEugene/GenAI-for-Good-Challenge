import sys; sys.path.insert(0, '5.scripts')
# Independent recount (csv module, no pandas) of the figures in the montreal_trees answers.
import csv
from collections import Counter
from mqa.core import DATA, manifest
from mqa.families._montreal_trees_data import family_sids


def rows(name, enc=None):
    p = DATA / manifest()[family_sids()[name]]["File"]
    raw = p.read_bytes()
    try:
        raw.decode("utf-8"); enc = "utf-8"
    except UnicodeDecodeError:
        enc = "cp1252"
    with open(p, encoding=enc, newline="") as f:
        return list(csv.reader(f))


def dhp(vals):
    b = sum(1 for v in vals if not v.strip())
    f = [float(v.replace(",", ".")) for v in vals if v.strip()]
    return b, sum(1 for x in f if x == 0), sum(1 for x in f if x < 0)


cur = rows("current.csv"); h = cur[0]; cur = cur[1:]
ix = {k: h.index(k) for k in ("INV_TYPE", "EMP_NO", "ARROND", "ARROND_NOM", "DHP", "Date_Releve", "Date_Plantation")}
print("CHECK current INV_TYPE counts / rows:", dict(Counter(r[ix["INV_TYPE"]] for r in cur)), len(cur))
print("CHECK current DHP blank/zero/neg:", dhp([r[ix["DHP"]] for r in cur]))
print("CHECK current distinct INV_TYPE+EMP_NO:", len({(r[ix["INV_TYPE"]], r[ix["EMP_NO"]]) for r in cur}))
print("CHECK current ARROND->ARROND_NOM pairs (is 24 Lachine?):", sorted(Counter((r[ix["ARROND"]], r[ix["ARROND_NOM"]]) for r in cur).items(), key=lambda t: int(t[0][0])))
print("CHECK current Date_Plantation blank:", sum(1 for r in cur if not r[ix["Date_Plantation"]].strip()))
print("CHECK current Date_Releve < Date_Plantation:", sum(1 for r in cur if r[ix["Date_Releve"]] and r[ix["Date_Plantation"]] and r[ix["Date_Releve"]][:10] < r[ix["Date_Plantation"]][:10]))

hi = rows("history.csv"); hh = hi[0]; hi = hi[1:]
print("CHECK history rows / distinct pairs / DHP blank,zero,neg:", len(hi), len({(r[0], r[1]) for r in hi}), dhp([r[2] for r in hi]))

no = rows("north.csv"); nh = no[0]; no = no[1:]
print("CHECK north rows / field counts:", len(no), dict(Counter(len(r) for r in no)))
k = Counter((r[nh.index("Arrond")], r[nh.index("Invent")], r[nh.index("No_empl")]) for r in no)
print("CHECK north distinct keys / keys>1 / rows in them:", len(k), sum(1 for v in k.values() if v > 1), sum(v for v in k.values() if v > 1))
d = nh.index("DHP")
print("CHECK north DHP blank,zero,neg (as parsed):", dhp([r[d] for r in no if len(r) > d]))
# rows shifted by an unquoted decimal comma: DHP integer part, next field a bare integer; a DHP of '0' there is really 0.x
sh = [r for r in no if len(r) > d + 1 and r[d + 1].isdigit() and len(r[d + 1]) <= 2]
print("CHECK north shifted rows / of them DHP=='0' (zero count inflated by this many):", len(sh), sum(1 for r in sh if r[d].strip() == "0"))
lab = Counter(r[nh.index("Essence_Latin")].strip() for r in no)
print("CHECK north distinct Essence_Latin non-blank / SANS REMPLACEMENT, A CHOISIR, VACANT:", len([x for x in lab if x]), lab["SANS REMPLACEMENT"], lab["A CHOISIR"], lab["VACANT"])
print("CHECK north X/Y non-blank rows:", sum(1 for r in no if r[nh.index("X")].strip() and r[nh.index("Y")].strip()))

ou = rows("outremont.csv"); oh = ou[0]; ou = ou[1:]
print("CHECK outremont rows / INV_TYPE non-blank / DHP blank,zero,neg:", len(ou), sum(1 for r in ou if r[0].strip()), dhp([r[oh.index("DHP")] for r in ou]))
cx, cy = oh.index("Coord_X"), oh.index("Coord_Y")
print("CHECK outremont complete Coord_X/Y, Lat/Lon:", sum(1 for r in ou if r[cx].strip() and r[cy].strip()), sum(1 for r in ou if r[oh.index("Latitude")].strip() and r[oh.index("Longitude")].strip()))
print("CHECK outremont Rue starting PARC / filled Rue:", sum(1 for r in ou if r[oh.index("Rue")].strip().upper().startswith("PARC")), sum(1 for r in ou if r[oh.index("Rue")].strip()))
