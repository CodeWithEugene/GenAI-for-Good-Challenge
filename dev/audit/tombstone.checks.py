import sys; sys.path.insert(0, '5.scripts')
from mqa.core import Sources, manifest
from mqa.families import _tombstone_cells as C, _tombstone_ocr as T, tombstone as TB

S = Sources(tuple(s for s, r in manifest().items() if r["Original_File"] in (TB.S1, TB.S2, TB.AN, TB.SG)))
p1, p2 = S.path(TB.S1), S.path(TB.S2)
for nm in ("Stage", "Theatre"):  # expect 2 and 1/2 by eye; (value, vote share, reads)
    r = C.storey_read(p2, nm)
    print(f"CHECK 117d1775 storey read {nm}: {r and (r[0], round(r[1], 2), r[2], r[3])}")
horiz, vert = C._streets(p1, p2)
print(f"CHECK 997501b5 horizontal streets (y): {horiz}")
print(f"CHECK 997501b5 vertical streets (x): {vert}; ordinal labels read: {C._label_x(p2)}")
for nm in ("Pioneer Livery", "Occidental Hotel", "Arizona Brewery"):
    loc = TB.locate(S, nm)
    c = C.cell_of(S, loc["box"]) if loc else None
    print(f"CHECK 997501b5 cell of {nm}: box={loc and loc['box']} cell={c}")
print(f"CHECK 997501b5 is_street Pioneer Livery: {TB.is_street(S, 'Pioneer Livery')}; Fremont: {TB.is_street(S, 'Fremont')}")
tx = T.block_texts(p1, "notes", script=True)
v, txt, alts = TB.hydrants(p1, tx)
print(f"CHECK 96b19d08 hydrants: {v} | {txt[:200]}")
