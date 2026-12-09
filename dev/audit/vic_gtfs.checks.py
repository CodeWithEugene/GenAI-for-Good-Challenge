import sys; sys.path.insert(0, '5.scripts')
from datetime import date
from mqa.core import Sources, load_questions
from mqa.families import vic_gtfs
from mqa.families._vic_gtfs_data import STEP_FREE, civil, graph, gtfs_secs, services_on, shortest, table

q = next(q for q in load_questions("Test") if vic_gtfs.match(q))
S = Sources(q.source_ids)
T = lambda n, **k: table(str(S.path(n)), **k)
p, tr, cal, cd = T("pathways.txt"), T("trips.txt"), T("calendar.txt"), T("calendar_dates.txt")
st, tf, ro = T("stops.txt"), T("transfers.txt"), T("routes.txt")

print("CHECK zero-time pathways: n0=%d blank=%d bidir0=%s" % (
    (p.traversal_time == "0").sum(), (p.traversal_time == "").sum(), list(p[p.traversal_time == "0"].is_bidirectional)))
pp = str(S.path("pathways.txt"))
sf = frozenset(STEP_FREE)
print("CHECK BON out/back/bi:", shortest(graph(pp, sf), "11229", "vic:rail:BON_EN3")[0],
      shortest(graph(pp, sf), "vic:rail:BON_EN3", "11229")[0], shortest(graph(pp, sf, True), "vic:rail:BON_EN3", "11229")[0])
print("CHECK FGS EN1 all/sf/nolift:", shortest(graph(pp, None), "vic:rail:FGS_EN1", "10920")[0],
      shortest(graph(pp, sf), "vic:rail:FGS_EN1", "10920")[0],
      shortest(graph(pp, frozenset(STEP_FREE - {"5"})), "vic:rail:FGS_EN1", "10920")[0])
print("CHECK FGS EN2 links:", len(p[(p.from_stop_id == "vic:rail:FGS_EN2") | (p.to_stop_id == "vic:rail:FGS_EN2")]))
for d in (date(2026, 11, 4), date(2026, 12, 26), date(2026, 12, 28)):
    sv = services_on(cal, cd, d)
    a = tr[tr.service_id.isin(sv["final"])]
    b = tr[tr.service_id.isin(sv["base"])]
    print("CHECK day", d, "final", len(a), "base", len(b), "bike2", int((a.bikes_allowed == "2").sum()))
print("CHECK trips: n=%d distinct=%d bike2_all=%d" % (len(tr), tr.trip_id.nunique(), (tr.bikes_allowed == "2").sum()))
end = cal.end_date.max()
print("CHECK routes with trips on end-date services:", tr[tr.service_id.isin(cal[cal.end_date == end].service_id)].route_id.nunique(), "of", len(ro))
print("CHECK stops by location_type:", st.location_type.value_counts().to_dict(), "shapes ok via h_shapes")
for sid in ("11214", "11213"):
    n = tf[(tf.from_stop_id == sid) | (tf.to_stop_id == sid)]
    print("CHECK transfers touching stop", sid, len(n))
print("CHECK Flinders stops:", st[st.stop_name.str.contains("Flinders Street")][["stop_id", "location_type", "platform_code"]].values.tolist()[:8])
s0 = T("stop_times.txt", usecols=("trip_id", "stop_id", "arrival_time", "departure_time", "stop_sequence"))
for tid in ("02-BEG--74-T2-3084", "02-BEG--74-T2-3076"):
    r = s0[s0.trip_id == tid].assign(i=lambda x: x.stop_sequence.astype(int)).sort_values("i")
    print("CHECK", tid, "first", r.iloc[0].stop_id, r.iloc[0].departure_time, "last", r.iloc[-1].stop_id, r.iloc[-1].arrival_time,
          "n11214", int((r.stop_id == "11214").sum()))
loc, utc = civil(date(2026, 11, 7), gtfs_secs("27:49:00"), "Australia/Melbourne")
print("CHECK civil 27:49:", loc.isoformat(), utc.isoformat())
