import sys; sys.path.insert(0, '5.scripts')
import pandas as pd
from mqa.families import _dft_road_casualty_data as D

sid = lambda n: D.find_sid(n)
col, veh, cas = (D.table(D.path(sid(n))) for n in (D.COLLISION, D.VEHICLE, D.CASUALTY))
met = col[col.police_force == 1]
dt = pd.to_datetime(met.date, format="%d/%m/%Y")
print("CHECK 4bbadf49 Met Sunday 00:00-02:00 by date:", int(((dt.dt.dayofweek == 6) & (met.time >= "00:00") & (met.time < "02:00")).sum()))
print("CHECK 4bbadf49 same by day_of_week=1:", int(((met.day_of_week == 1) & (met.time >= "00:00") & (met.time < "02:00")).sum()))
print("CHECK 8da04745 Met 30/03/2025 rows:", int((met.date == "30/03/2025").sum()), "times lt 01:00:", int(((met.date == "30/03/2025") & (met.time < "01:00")).sum()))
print("CHECK 95e3380b Met 03/04 and 04/03:", int((met.date == "03/04/2025").sum()), int((met.date == "04/03/2025").sum()))
d = pd.to_datetime(col.date, format="%d/%m/%Y")
print("CHECK e6b6f2b8 mismatches (1=Sunday):", int((((d.dt.dayofweek + 1) % 7 + 1) != col.day_of_week).sum()), "of", len(col), "bad time/date NaN:", int(col.time.isna().sum()))
wm = cas.merge(col[["collision_index", "police_force", "date", "time"]], on="collision_index")
wm = wm[wm.police_force == 20]
print("CHECK 5f4214ba WM under16/missing/zero/total:", int(wm.age_of_casualty.between(0, 15).sum()), int((wm.age_of_casualty == -1).sum()), int((wm.age_of_casualty == 0).sum()), len(wm))
k = wm[wm.age_of_casualty.between(0, 15)]
dd = pd.to_datetime(k.date, format="%d/%m/%Y")
g = k[(dd.dt.dayofweek <= 4) & (((k.time >= "08:00") & (k.time < "09:00")) | ((k.time >= "15:00") & (k.time < "16:00")))]
print("CHECK ae16906e WM window casualties/collisions/pedestrians:", len(g), g.collision_index.nunique(), int((g.casualty_class == 3).sum()))
for f, n in ((43, "TV"), (44, "HANTS")):
    x = cas.merge(col[["collision_index", "police_force"]], on="collision_index")
    x = x[x.police_force == f]
    print("CHECK severity", n, "rec serious", int((x.casualty_severity == 2).sum()), "adj", round(float(x.loc[x.casualty_severity != 1, "casualty_adjusted_severity_serious"].sum()), 4),
          "fatal", int((x.casualty_severity == 1).sum()), "ibrs", int((x.casualty_injury_based == 1).sum()), "of", len(x))
rev = D.table(D.path(sid(D.REVISIONS)))
print("CHECK 3bca02ef revision rows:", rev[rev.accident_index == "199850A310813"][["variable", "previously_published_value", "replacement_value"]].values.tolist())
print("CHECK 9b9f36d6 rows/distinct stored/distinct year+ref:", len(rev), rev.accident_index.nunique(), (rev.accident_year.astype(str) + rev.accident_ref_no).nunique())
bus = veh[(veh.vehicle_type == 11) & veh.collision_index.isin(met.collision_index)]
print("CHECK eadef066 Met bus vehicles/collisions:", len(bus), bus.collision_index.nunique(), "vehicle_type 10:", int(((veh.vehicle_type == 10) & veh.collision_index.isin(met.collision_index)).sum()))
print("CHECK ae4f7601 casualty_type 23 rows:", int((cas.casualty_type == 23).sum()), "GB collisions:", len(col))
print("CHECK 19015b3f casualty/vehicle:", cas[(cas.collision_index == "2025010606376")][["casualty_reference", "vehicle_reference", "casualty_class", "age_of_casualty"]].values.tolist(),
      veh[(veh.collision_index == "2025010606376")][["vehicle_reference", "vehicle_type", "age_of_driver"]].values.tolist())
