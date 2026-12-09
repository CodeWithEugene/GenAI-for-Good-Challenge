import sys; sys.path.insert(0, '5.scripts')
"""Independent re-computation of the sepa_lidar answers (GDAL rasterisation, laspy chunks). Read-only."""
import json
import itertools

import laspy
import numpy as np
import rasterio
from rasterio.features import geometry_mask
from shapely.geometry import shape

from mqa.families import _sepa_lidar_data as D

g, s, t, laz, cs = (D.family_sid(n) for n in (D.GEOJSON, D.DSM, D.DTM, D.LAZ, D.COSTS))
with rasterio.open(D.path(s)) as a, rasterio.open(D.path(t)) as b:
    S, T = a.read(1, masked=True).astype("float64"), b.read(1, masked=True).astype("float64")
    tr, shp = a.transform, a.shape
    print("CHECK grid AREA_OR_POINT/nodata/res/shape:", a.tags().get("AREA_OR_POINT"), a.nodata, b.nodata, a.res, shp, tr.c, tr.f)
valid = ~(np.ma.getmaskarray(S) | np.ma.getmaskarray(T) | ~np.isfinite(S.filled(0)) | ~np.isfinite(T.filled(0)))
d = np.where(valid, S.filled(0) - T.filled(0), np.nan)
v = d[valid]
print("CHECK 29d0ff6c valid pairs / negative / share% / min:", v.size, int((v < 0).sum()), round((v < 0).sum() / v.size * 100, 4), round(v.min(), 4))

feats = {f["id"]: (f["properties"]["name"], shape(f["geometry"])) for f in json.loads(D.path(g).read_text())["features"]}
masks = {}
for fid, (name, poly) in feats.items():
    masks[fid] = geometry_mask([poly], out_shape=shp, transform=tr, invert=True, all_touched=False) & valid
    m = masks[fid]; x = d[m]; adm = x[(x >= 0) & (x <= 30)]
    print(f"CHECK {name[:12]}: n={x.size} ge6={int((x >= 6).sum())} mean={x.mean():.5f} admmean={adm.mean():.5f} "
          f"admp95={np.percentile(adm, 95):.5f} max={x.max():.3f} fail={x.size - adm.size}")
eb = next(f for f, (n, _) in feats.items() if n.startswith("Eastern"))
import shapely
filled = geometry_mask([shapely.Polygon(feats[eb][1].exterior)], out_shape=shp, transform=tr, invert=True) & valid
print("CHECK ffb2961c hole filled ge6 / holed ge6 / hole px:", int((d[filled] >= 6).sum()), int((d[masks[eb]] >= 6).sum()), int(filled.sum() - masks[eb].sum()))

nq = next(f for f, (n, _) in feats.items() if n.startswith("North quay")); ic = next(f for f, (n, _) in feats.items() if n.startswith("Inspection"))
u = masks[nq] | masks[ic]
print("CHECK 97eb78f5 union ge6 / naive:", int((d[u] >= 6).sum()), int((d[masks[nq]] >= 6).sum() + (d[masks[ic]] >= 6).sum()))

costs = {f: (n, c) for f, n, c in D.audit_costs(cs)}
best = []
for p in itertools.combinations(costs, 2):
    cost = round(sum(costs[f][1] for f in p), 2)
    k = int((d[masks[p[0]] | masks[p[1]]] >= 6).sum())
    best.append((k, cost, tuple(costs[f][0] for f in p)))
best.sort(reverse=True)
print("CHECK 1253846b pairs by area (area px, cost, names), top 4 incl. over-budget:", [(k, c_, n) for k, c_, n in best[:4]])
print("CHECK 1253846b best within 23000:", next(x for x in best if x[1] <= 23000))
print("CHECK cost formula max deviation:", max(abs(round(5000 + 0.08 * feats[f][1].area, 2) - costs[f][1]) for f in costs))

# points: independent chunked pass (class counts, max Z, per-study counts via shapely on bbox-prefiltered chunks)
cls = {}; zmax = -1e9; zmaxc = None; per = {f: {} for f in feats}; eb_z2 = []
with laspy.open(D.path(laz)) as r:
    print("CHECK 8dfeceb1 header count / vlrs (id) / creation:", r.header.point_count, [(v.user_id, v.record_id) for v in r.header.vlrs], r.header.creation_date)
    print("CHECK e386822f returns by number / point_source ids later:", list(r.header.number_of_points_by_return))
    srcs = set()
    for ch in r.chunk_iterator(2_000_000):
        c_ = np.asarray(ch.classification); z = np.asarray(ch.z)
        for k, n in zip(*np.unique(c_, return_counts=True)): cls[int(k)] = cls.get(int(k), 0) + int(n)
        i = int(np.argmax(z))
        if z[i] > zmax: zmax, zmaxc = float(z[i]), int(c_[i])
        srcs.update(int(x) for x in np.unique(ch.point_source_id))
        x_, y_ = np.asarray(ch.x), np.asarray(ch.y)
        for f, (n_, poly) in feats.items():
            x0, y0, x1, y1 = poly.bounds
            sel = (x_ >= x0) & (x_ <= x1) & (y_ >= y0) & (y_ <= y1)
            if sel.any():
                ins = shapely.intersects_xy(poly, x_[sel], y_[sel])
                cc = c_[sel][ins]
                for k, n in zip(*np.unique(cc, return_counts=True)): per[f][int(k)] = per[f].get(int(k), 0) + int(n)
                if f == eb: eb_z2.append(z[sel][ins][cc == 2])
print("CHECK 6705ba92/191501a2 class counts, total:", cls, sum(cls.values()))
print("CHECK ac280272 max Z / class / header maxz:", round(zmax, 3), zmaxc)
print("CHECK e386822f source ids:", sorted(srcs))
for f, (n_, _) in feats.items():
    print(f"CHECK points {n_[:12]}: total={sum(per[f].values())} by class={dict(sorted(per[f].items()))}")
z2 = np.concatenate(eb_z2)
print("CHECK 53949fcf Eastern code-2 n / p95 Z:", z2.size, round(float(np.percentile(z2, 95)), 4))
