import sys; sys.path.insert(0, '5.scripts')
import csv, glob, io, json, math, re, zipfile
from collections import Counter

# Independent re-computation (no family code) of every figure the seremban_3dbag answers state.
def src(n): return glob.glob(f'2.data/sources/*__{n}')[0]
def chk(i, what, fn):
    try: v = fn()
    except Exception as e: v = 'ERR ' + repr(e)[:80]
    print(f'CHECK {i} {what}: {str(v)[:240]}')

# ---------- GTFS ----------
def rd(p):
    z = zipfile.ZipFile(p)
    return {n[:-4]: list(csv.DictReader(io.StringIO(z.read(n).decode('utf-8-sig')))) for n in z.namelist() if n.endswith('.txt')}
F = {k: rd(src(f'seremban_{k}.zip')) for k in 'ab'}
def mm(t): h, m = t.split(':')[:2]; return int(h) * 60 + int(m)
def hh(m): return f'{m // 60:02d}:{m % 60:02d}'
def key(s): return re.sub(r'[^a-z0-9]', '', s.lower()).replace('one', '1')
def grp(*ls): ks = {key(x) for x in ls}; return lambda n: key(n) in ks
PD, T1, NS, KL = grp('TERMINAL PORT DICKSON'), grp('TERMINAL ONE', 'TERMINAL1'), grp('NILAI SENTRAL'), grp('KLIA2')
DAY = '20261103'
TRIPS = []
for k, f in F.items():
    nm = {s['stop_id']: s['stop_name'].strip().upper() for s in f['stops']}
    act = {c['service_id'] for c in f['calendar'] if c['start_date'] <= DAY <= c['end_date'] and c['tuesday'] == '1'}
    tr = {t['trip_id']: t for t in f['trips'] if t['service_id'] in act}
    by = {}
    for r in f['stop_times']:
        if r['trip_id'] in tr: by.setdefault(r['trip_id'], []).append(r)
    for t, rows in by.items():
        rows.sort(key=lambda r: int(r['stop_sequence']))
        TRIPS.append((k, t, tr[t]['route_id'], [(nm.get(r['stop_id'], '?'), mm(r['arrival_time']), mm(r['departure_time']),
                      r.get('pickup_type', ''), r.get('drop_off_type', ''), r['stop_id']) for r in rows]))

def rides(o, d, routes=None):
    out = set()
    for k, t, rt, rows in TRIPS:
        if routes and rt not in routes: continue
        for i, a in enumerate(rows):
            if o(a[0]) and a[3] != '1':
                for b in rows[i + 1:]:
                    if d(b[0]) and b[4] != '1': out.add((a[2], b[1], rt, t))
    return out

def best(o, b, c, t0, tr, late=None):
    late = late or {}
    L = lambda r: r[1] + late.get((r[2], r[0]), 0)
    its = [(L(r), (r,)) for r in rides(o, c) if r[0] >= t0]
    R2 = rides(b, c)
    for r1 in rides(o, b):
        if r1[0] >= t0:
            its += [(r2[1], (r1, r2)) for r2 in R2 if r2[3] != r1[3] and r2[0] >= L(r1) + tr]
    return sorted(its, key=lambda x: (x[0], -x[1][0][0], len(x[1])))
def show(it): return hh(it[0]) + ' ' + ' + '.join(f'{r[2]} {hh(r[0])}>{hh(r[1])}' for r in it[1])

chk('0070918e', 'N30A arr T1 08:54; T1->NS rides dep>=09:02 (dep,arr,route)',
    lambda: ([r[:3] for r in rides(PD, T1, {'N30A'}) if r[1] == 534][:2], sorted(r[:3] for r in rides(T1, NS) if 542 <= r[0] <= 600)[:5]))
chk('129e782e', 'best PD>T1>NS from 07:25 (top 3)', lambda: [show(x) for x in best(PD, T1, NS, 445, 8)[:3]])
chk('6bf68aff', 'T1>NS>KL by 08:45 with N50 07:30 +3 late; late option',
    lambda: ([show(x) for x in best(T1, NS, KL, 0, 8, {('N50', 450): 3}) if x[0] <= 525][:3],
             [show(x) for x in best(T1, NS, KL, 0, 8, {('N50', 450): 3}) if x[1][0][2] == 'N50' and x[1][0][0] == 450][:1]))
chk('bf42399c', 'best T1>NS>KL from 07:12 (top 3)', lambda: [show(x) for x in best(T1, NS, KL, 432, 8)[:3]])
chk('1922f8cc', 'direct N50/N52 T1>NS dep>=08:10 earliest arr',
    lambda: sorted((r[1], r[0], r[2]) for r in rides(T1, NS, {'N50', 'N52'}) if r[0] >= 490)[:3])
chk('524c7138', 'N57 dep from NS in [07:00,09:00): n, times, end stops', lambda: (lambda w: (len(w), [hh(x[0]) for x in w], {x[1] for x in w}))(
    sorted({(a[2], rows[-1][0]) for k, t, rt, rows in TRIPS if rt == 'N57' for a in rows[:-1] if NS(a[0]) and 420 <= a[2] < 540})))
def fl():
    rr = rides(NS, KL); return (len({r[3] for r in rr}), hh(min(r[0] for r in rr)), hh(max(r[0] for r in rr)), {r[2] for r in rr}, max(r[0] for r in rr) >= 1440)
chk('fbb9044e', 'NS>KL trips, first, last, routes, any>=24:00', fl)
S = {k: F[k]['stops'] for k in 'ab'}
chk('121f2e2d', 'rows a,b; distinct ids; shared; shared rows identical; coord pairs; parent_station used', lambda: (
    len(S['a']), len(S['b']), len({s['stop_id'] for k in 'ab' for s in S[k]}), len({s['stop_id'] for s in S['a']} & {s['stop_id'] for s in S['b']}),
    {tuple(s.items()) for s in S['a']} >= {tuple(s.items()) for s in S['b'] if s['stop_id'] in {x['stop_id'] for x in S['a']}},
    len({(s['stop_lat'], s['stop_lon']) for k in 'ab' for s in S[k]}), any(s['parent_station'].strip() for k in 'ab' for s in S[k])))
chk('35bf771d', 'routes a,b,overlap; routes without trips', lambda: (
    len(F['a']['routes']), len(F['b']['routes']), len({r['route_id'] for r in F['a']['routes']} & {r['route_id'] for r in F['b']['routes']}),
    [r['route_id'] for k in 'ab' for r in F[k]['routes'] if r['route_id'] not in {t['route_id'] for t in F[k]['trips']}]))
chk('99786b9c', 'wheelchair cols; fare members; calendar_dates',
    lambda: ([c for k in 'ab' for t in ('trips', 'stops') for c in F[k][t][0] if 'wheel' in c], [m for k in 'ab' for m in F[k] if 'fare' in m],
             [m for k in 'ab' for m in F[k] if 'calendar_dates' in m], [(k, c['start_date'], c['end_date'], ''.join(c[d] for d in 'monday tuesday wednesday thursday friday saturday sunday'.split())) for k in 'ab' for c in F[k]['calendar']]))
chk('ac7e3c34', 'pickup/drop_off value counts in stop_times',
    lambda: (Counter(r.get('pickup_type') for k in 'ab' for r in F[k]['stop_times']), Counter(r.get('drop_off_type') for k in 'ab' for r in F[k]['stop_times'])))

# ---------- 3DBAG ----------
P = {n: json.load(open(src(f'3dbag_page_{n}.json'), encoding='utf-8')) for n in 'ab'}
def sub(a, b): return [a[i] - b[i] for i in range(3)]
def cr(a, b): return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
def dt(a, b): return sum(x * y for x, y in zip(a, b))
def dec(pg, ft):
    s, t = pg['metadata']['transform']['scale'], pg['metadata']['transform']['translate']
    return [[v[i] * s[i] + t[i] for i in range(3)] for v in ft['vertices']]
def varea(ring):
    r = [sub(p, ring[0]) for p in ring]; s = [0.0] * 3
    for i in range(len(r)): c = cr(r[i], r[(i + 1) % len(r)]); s = [s[j] + c[j] / 2 for j in range(3)]
    return s
def nrm(v): return math.sqrt(dt(v, v))
def farea(rings): return nrm(varea(rings[0])) - sum(nrm(varea(r)) for r in rings[1:])
def geo(ft, lod): return next(g for o in ft['CityObjects'].values() if o['type'] == 'BuildingPart' for g in o['geometry'] if g['lod'] == lod and g['type'] == 'Solid')
def vol(Vs, g, mode):
    c0 = [sum(p[i] for p in Vs) / len(Vs) for i in range(3)]; t = 0.0
    for face in g['boundaries'][0]:
        for ring in face:
            Q = [sub(Vs[i], c0) for i in ring]; n = len(Q)
            if mode == 'cent':
                c = [sum(q[i] for q in Q) / n for i in range(3)]; t += sum(dt(c, cr(Q[i], Q[(i + 1) % n])) for i in range(n)) / 6
            else:
                k = {'f0': 0, 'f1': 1, 'fl': n - 1}[mode]; Qr = Q[k:] + Q[:k]; t += sum(dt(Qr[0], cr(Qr[i], Qr[i + 1])) for i in range(1, n - 1)) / 6
    return abs(t)
def find(n):
    return [(pn, pg, ft) for pn, pg in P.items() for ft in pg['features'] if ft['id'].endswith(n)]
def roof(pg, ft):
    g = geo(ft, '2.2'); Vs = dec(pg, ft); sm = g['semantics']
    return [(i, sm['surfaces'][s], [[Vs[j] for j in r] for r in g['boundaries'][0][i]]) for i, s in enumerate(sm['values'][0]) if sm['surfaces'][s]['type'] == 'RoofSurface']

pn, pg, ft = find('4563')[0]
Vs = dec(pg, ft)
def vols():
    o = []
    for m in ('f0', 'f1', 'fl', 'cent'):
        a, b = vol(Vs, geo(ft, '1.2'), m), vol(Vs, geo(ft, '2.2'), m)
        o.append(f'{m}:{a:.3f}/{b:.3f}/{(a - b) / a * 100:.3f}%')
    return ' '.join(o)
chk('129b49fc c885caff', 'focus LoD1.2/LoD2.2 volume / reduction by triangulation; copies decode equal',
    lambda: (vols(), max(abs(x - y) for p, q in zip(dec(find('4563')[0][1], find('4563')[0][2]), dec(find('4563')[1][1], find('4563')[1][2])) for x, y in zip(p, q))))
def roofs():
    rf = roof(pg, ft); a3 = sum(farea(r[2]) for r in rf); ax = sum(abs(varea(r[2][0])[2]) for r in rf)
    at = ft['CityObjects'][ft['id']]['attributes']; s = at['b3_opp_dak_plat'] + at['b3_opp_dak_schuin']
    return f'n={len(rf)} 3D={a3:.3f} top={ax:.3f} miss={(a3 - ax) / a3 * 100:.3f}% attr={s:.2f} diff={a3 - s:.3f} ({(a3 - s) / s * 100:.2f}%)'
chk('62f14f1c adb69e30', 'focus roof 3D, top-down, miss %, attrs', roofs)
def solar():
    tot, seen, per = 0.0, set(), {}
    for n, p in P.items():
        for f in p['features']:
            if f['id'] in seen: continue
            seen.add(f['id']); per[f['id'][-4:]] = 0.0
            for i, sf, rings in roof(p, f):
                if 15 <= sf['b3_hellingshoek'] <= 50 and 90 <= sf['b3_azimut'] <= 180:
                    per[f['id'][-4:]] += farea(rings)
    tot = sum(per.values())
    return {k: round(v, 3) for k, v in per.items()}, round(tot, 4), round(tot * .55, 4), round(tot * .55 * .2, 4)
chk('0658934a 080a2f5a', 'solar screen per building, total m2, panel m2, kWp', solar)
chk('812a8e8e', '4561 roof faces n, area', lambda: (lambda r: (len(r), round(sum(farea(x[2]) for x in r), 3)))(roof(find('4561')[0][1], find('4561')[0][2])))
def cnt():
    ids = [f['id'] for p in P.values() for f in p['features']]
    return len(ids), len(set(ids)), [(len(p['features']), p['numberReturned'], p['numberMatched'], len(sum((list(f['CityObjects']) for f in p['features']), []))) for p in P.values()]
chk('6c65faf4 ab52bffb', 'features, distinct, per page (features, numberReturned, numberMatched, CityObjects)', cnt)
chk('fe1de9b3', '4563 bouwjaar, tijdstipregistratie', lambda: (lambda a: (a['oorspronkelijkbouwjaar'], a['tijdstipregistratie'], a['begingeldigheid']))(ft['CityObjects'][ft['id']]['attributes']))
