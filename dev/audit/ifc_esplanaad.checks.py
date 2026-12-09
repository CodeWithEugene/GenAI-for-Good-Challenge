import sys; sys.path.insert(0, '5.scripts')
from mqa.core import Question, Retrieval, Sources, manifest
from mqa.families import _ifc_esplanaad_model as M
from mqa.families import ifc_esplanaad as F

m = manifest()
ifc = next(k for k, v in m.items() if v["Original_File"] == F.IFC)
xl = next(k for k, v in m.items() if v["Original_File"] == F.XLSX)
S = Sources([ifc, xl])
p, wb = str(S.path(F.IFC)), str(S.path(F.XLSX))

# workbook rows (cannot be read directly): confirms requirement names, columns, example value and mapping text
for r, v in M.workbook_rows(wb, "AR_Ruum"):
    if 11 <= r <= 14:
        print("CHECK wb row", r, {c: str(x)[:22] for c, x in v.items() if c in "BCDEF"})

for n in ("119", "3-1", "3-3", "23-2"):
    g = M.body(p, n)
    print(f"CHECK geom {n}: fp={g['fp'].area:.4f} bbox={M.bbox_area(g['bbox']):.4f} z={g['zmin']:.3f}-{g['zmax']:.3f}")
a, b = M.body(p, "3-1")["fp"], M.body(p, "3-3")["fp"]
print(f"CHECK 3-1/3-3 distance={a.distance(b):.4f} touch={a.intersects(b)}")
fa, ba = M.body(p, "119")["fp"].area, M.bbox_area(M.body(p, "119")["bbox"])
print(f"CHECK 119 overstate%={(ba - fa) / fa * 100:.4f} charge={fa * 12:.4f} margin={800 - fa * 12:.4f}")
for st in ("1.korrus", "2.korrus"):
    sel = [s for s in M.spaces(p) if s["storey"] == st]
    ok = [M.parse_area(M.ar(s, "120")) for s in sel]
    print(f"CHECK {st}: n={len(sel)} valid={sum(v is not None for v in ok)} sum={sum(v for v in ok if v is not None):.2f}")

# composed answers for the touched question types
def ans(q):
    R = Retrieval()
    F.retrieve(Question("x", "c", "d", q, "", (ifc, xl)), S, R)
    return R.draft(), [e[2][:50] + " | " + e[3][:60] for e in R.evidence]

for q in ("Could these space flags and areas alone tell us annual heating consumption in kWh?",
          "Could we describe this export as an as-built record? What project-phase label does the file supply?",
          "The security-zone field for room 3-1 says Undefined. Can we tell visitors it has unrestricted public access?"):
    d, ev = ans(q)
    print("CHECK answer:", d[-130:]); print("CHECK evidence:", [e[:70] for e in ev])
