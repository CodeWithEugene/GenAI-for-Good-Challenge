import sys; sys.path.insert(0, '5.scripts')
from shapely.geometry import box

from mqa.core import manifest
from mqa.families import _worldcover_data as D

M = manifest()
P = {r["Original_File"]: D.data_path(s) for s, r in M.items() if r["Original_File"] in (
    "cape_town_2020.tif", "cape_town_2021.tif", "ethekwini_north_2021.tif", "municipalities.geojson")}
G = P["municipalities.geojson"]
ct, et = P["cape_town_2021.tif"], P["ethekwini_north_2021.tif"]
fc, fe = D.feature_for(ct, G), D.feature_for(et, G)

# 02b49f14: coverage % three ways (densified Geod = code, raw Geod, valid-cell area / boundary area)
rb = box(*D.raster_meta(et)["bounds"])
inter = fe["geom"].intersection(rb)
dens = D.geod_area(inter) / fe["area"] * 100
raw = abs(D.GEOD.geometry_area_perimeter(inter)[0]) / abs(D.GEOD.geometry_area_perimeter(fe["geom"])[0]) * 100
tb = D.tab(et, G, fe["i"])["in"]
cells = sum(v[1] for k, v in tb.items() if k) / fe["area"] * 100
print(f"CHECK 02b49f14 coverage % densified={dens:.4f} raw={raw:.4f} cellsum/boundary={cells:.4f}")

# 02b49f14 / a5cef3fb: boundary extent vs window edge (south gap, no west gap)
x0, y0, x1, y1 = fe["geom"].bounds
print(f"CHECK a5cef3fb boundary bounds W={x0:.4f} S={y0:.4f} E={x1:.4f} N={y1:.4f}; window={tuple(round(v, 4) for v in D.raster_meta(et)['bounds'])}")
print("CHECK a5cef3fb tile of boundary south point:", D.tile_name(x0 + 0.5, y0 + 0.01), "own tag:", D.raster_meta(et)["tile"])

# c402917d / e356b57c: sums of displayed class areas vs unrounded total (1,429.8 + cropland vs 1,867.9)
t = D.tab(ct, G, fc["i"])["in"]
km = lambda k: t.get(k, (0, 0.0))[1] / 1e6
nat = sum(km(k) for k in (10, 20, 30, 90))
print(f"CHECK c402917d natural={nat:.3f} crop={km(40):.3f} all={nat + km(40):.3f} valid={sum(v[1] for v in t.values()) / 1e6:.3f}")
print(f"CHECK e356b57c classes 95={km(95):.4f} 100={km(100):.4f} 60={km(60):.3f}")

# 14703786: mean cell area and nominal overstatement for tree cover
n10, a10 = t[10]
print(f"CHECK 14703786 tree cells={n10} area={a10 / 1e6:.3f} km2 nominal={n10 * 100 / 1e6:.3f} mean={a10 / n10:.2f} m2")

# e9b4268e: water-excluded share
aw = km(80)
tot = sum(v[1] for v in t.values()) / 1e6
print(f"CHECK e9b4268e water={aw:.3f} share_incl={a10 / 1e6 / tot * 100:.4f} share_excl={a10 / 1e6 / (tot - aw) * 100:.4f}")

# fab52e51: joint-valid comparison totals
xt = D.xtab(P["cape_town_2020.tif"], ct, G, fc["i"])
n = sum(v[0] for v in xt.values())
ch = sum(v[0] for (a, b), v in xt.items() if a != b)
print(f"CHECK 1f1d2109 joint={n} changed={ch} pct={ch / n * 100:.4f} 10->50={xt.get((10, 50), (0, 0))[0]}")
