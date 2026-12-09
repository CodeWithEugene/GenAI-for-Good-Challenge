import sys; sys.path.insert(0, '5.scripts')
import numpy as np
from mqa.core import Sources, manifest
from mqa.families import _lidar_ftus_data as D

m = manifest()
sid = lambda nm: next(s for s, r in m.items() if r["Original_File"] == nm)
S = Sources([sid(x) for x in (D.LAZ, D.MAXG, D.MING)])
L = D.las(str(S.path(D.LAZ)))
f = 1200 / 3937
wh, cls, z = L["wh"], L["cls"], L["z"]
rn, nr = L["rn"], L["nr"]
print("CHECK 69df102e union/remain:", int((wh | np.isin(cls, [7, 18])).sum()), int((~(wh | np.isin(cls, [7, 18]))).sum()),
      "all c7/c18 withheld:", bool(wh[np.isin(cls, [7, 18])].all()))
g = cls == 2
print("CHECK 8d950ba0 class2 n/min/max m:", int(g.sum()), round(z[g].min() * f, 4), round(z[g].max() * f, 4), "withheld", int(wh[g].sum()))
print("CHECK 9215659b count header/records:", L["count"], L["n"])
print("CHECK eb520e72 class1 n/withheld:", int((cls == 1).sum()), int(wh[cls == 1].sum()))
i = int(np.argmin(z))
print("CHECK fc2b729f min z/class/wh:", z[i], int(cls[i]), bool(wh[i]), "header", L["mins"][2])
w = L["maxs"][0] - L["mins"][0]; h = L["maxs"][1] - L["mins"][1]
print("CHECK 09b82bdd header vs point extrema X,Y:", L["mins"][:2], L["maxs"][:2],
      float(L["X"].min() * L["scales"][0] + L["offsets"][0]), float(L["X"].max() * L["scales"][0] + L["offsets"][0]),
      float(L["Y"].min() * L["scales"][1] + L["offsets"][1]), float(L["Y"].max() * L["scales"][1] + L["offsets"][1]))
a = w * h * f * f
print("CHECK 09b82bdd area m2/density:", round(a, 4), round(L["count"] / a, 6))
fi, la = rn == 1, rn == nr
print("CHECK 891eeaf0 first n/share:", int(fi.sum()), round(fi.mean() * 100, 4), "header", L["by_return"][0])
print("CHECK 917d20c9 last/both/union:", int(la.sum()), int((fi & la).sum()), int((fi | la).sum()))
A, B = D.raster(str(S.path(D.MAXG))), D.raster(str(S.path(D.MING)))
a_, b_ = A["a"], B["a"]
mo = ~np.isnan(a_) & np.isnan(b_); bo = ~np.isnan(a_) & ~np.isnan(b_)
cell = abs(A["res"][0] * A["res"][1]) * f * f
print("CHECK 260fc976 max-only cells/ha/cell m2:", int(mo.sum()), round(mo.sum() * cell / 1e4, 4), round(cell, 6))
d = np.round(a_[bo] * 100) - np.round(b_[bo] * 100)
print("CHECK ce6bdea1 both/>=30 (0.01 ft)/raw float >=30:", int(bo.sum()), int((d >= 3000).sum()), int((a_[bo] - b_[bo] >= 30).sum()))
print("CHECK ce6bdea1 grid dtype/res/shape:", A["a"].dtype, A["res"], A["shape"])
g0, g1 = D.gps_dates(L)
print("CHECK b5196d31 tile gps dates (adjusted flag):", g0, g1, L["gps_adjusted"], L["created"])
print("CHECK e7c1c500 max z/class/wh:", z.max(), int(cls[np.argmax(z)]), bool(wh[np.argmax(z)]), round(z.max() * f, 4))
el = ~wh & ~np.isin(cls, [7, 18])
print("CHECK e7c1c500 highest eligible z/m:", z[el].max(), round(z[el].max() * f, 4))
print("CHECK 2f7e8409 crs:", D.crs_parts(L["crs"])["h_epsg"], D.crs_parts(L["crs"])["v_epsg"], L["crs"].to_epsg())
