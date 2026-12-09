import sys; sys.path.insert(0, '5.scripts')
# Independent recomputation of dublin_trees answers straight from the JSON files (no family code).
import glob, json, math
from collections import Counter
from itertools import combinations

D = json.load(open(glob.glob('2.data/sources/SRC_*__DCC.json')[0], encoding='utf-8'))
L = json.load(open(glob.glob('2.data/sources/SRC_*__DLR.json')[0], encoding='utf-8'))
POOR = 'Poor (Low Vitality/Extensive Defects)'
TALL = {'15 to 20m', '20 to 25m', 'Over 25m'}
key = lambda s: None if s is None else s.strip(' ').upper()
blank = lambda v: v is None or v.strip(' ') == ''
mean = lambda xs: sum(xs) / len(xs)
P = lambda tag, v: print(f'CHECK {tag}: {v}')

sc = Counter(key(x['Street']) for x in D if not blank(x['Street']))
P('013024a7 top street', sc.most_common(2))
P('013024a7 raw spellings', Counter(x['Street'] for x in D if key(x['Street']) == 'GRIFFITH AVENUE'))
P('94e61108 fairview', Counter(x['Street'] for x in D if key(x['Street']) == 'FAIRVIEW PARK'))
P('street strip() vs strip(" ") differ', sum(1 for x in D if x['Street'] and x['Street'].strip() != x['Street'].strip(' ')))
pt = [x for x in D if x['Condition'] == POOR and x['Height'] in TALL and x['Species'] != 'Suitable Planting Location']
ptc = Counter(key(x['Street']) for x in pt if not blank(x['Street']))
P('444c12be/b9f0f184 pt n, nonblank street, top', (len(pt), sum(not blank(x['Street']) for x in pt), ptc.most_common(7)))
cond = Counter(x['Condition'] for x in D)
P('04bdf36c poor, null, all', (cond[POOR], cond[None], len(D), round(cond[POOR] / len(D) * 100, 4), round(cond[POOR] / (len(D) - cond[None]) * 100, 4)))
age = Counter(x['Age'] for x in D)
P('6d57ac5d/9d24effd ancient, over mature, newly planted', (age['Ancient (Ruin)'], age['Over Mature (In natural decline)'], age['Newly Planted (Within 5 years)']))
P('7b96f9b6 poor height null', sum(1 for x in D if x['Condition'] == POOR and x['Height'] is None))
P('a40b495c dead, stump', (cond['Dead'], cond['Stump']))
ac = [x for x in D if (x['Species'] or '').startswith('Acer ')]
P('a70e1b34 acer n, poor', (len(ac), sum(x['Condition'] == POOR for x in ac)))
P('18983a50 keys, street null, street blank', (list(D[0]), sum(x['Street'] is None for x in D), sum(blank(x['Street']) for x in D)))
spl = [x for x in D if x['Species'] == 'Suitable Planting Location']
P('302f2280 spl n, conditions', (len(spl), Counter(x['Condition'] for x in spl)))
ic = Counter(x['ID'] for x in D)
P('70c29c7b rows, distinct, repeated', (len(D), len(ic), sum(v > 1 for v in ic.values())))
sp = Counter(x['Species'] for x in D if x['Species'] is not None)
P('99ca2ec3 distinct species, null', (len(sp), sum(x['Species'] is None for x in D)))
z = [x for x in D if x['ID'] == '0.00E+00']
P('c487c2b9 n, bldg non-null distinct, bldg null, species', (len(z), len({x['BuildingNumber'] for x in z if x['BuildingNumber'] is not None}), sum(x['BuildingNumber'] is None for x in z), len({x['Species'] for x in z if x['Species']})))
P('dd3d19ec height null', sum(x['Height'] is None for x in D))
E = {'00 to 05m': 0, '05 to 10m': 5, '10 to 15m': 10, '15 to 20m': 15, '20 to 25m': 20, 'Over 25m': 25}
hb = [E[x['Height']] for x in D if x['Height'] in E]
P('dddf2c7b band n, lower-edge mean, unknown band labels', (len(hb), round(mean(hb), 4), {x['Height'] for x in D} - set(E)))
P('536d820d spread 6-9m, labels', (sum(x['Spread'] == '6-9m (Diameter)' for x in D), sorted(s for s in {x['Spread'] for x in D} if s)))
P('536d820d areas', (round(math.pi * 9, 2), round(math.pi * 20.25, 2)))
cost = {'bushy park': 440, 'griffith avenue': 280, 'herbert park': 250, 'fairview park': 110, 'ringsend park': 170, 'st annes park': 80}
pr = sorted(((ptc.get(a.upper(), 0) + ptc.get(b.upper(), 0), a, b, cost[a] + cost[b]) for a, b in combinations(cost, 2) if cost[a] + cost[b] <= 550), reverse=True)
P('953f38f1 best pairs (cov, a, b, cost)', pr[:3])
# DLR
r607 = [x for x in L if x['Tree_code'] == 607]
P('1f776d8e/78088205 tree 607', r607)
mx = max(x['Act_height'] for x in L if isinstance(x['Act_height'], (int, float)))
P('305d78ae max, codes', (mx, [x['Tree_code'] for x in L if x['Act_height'] == mx]))
cn = Counter(x['Common_nam'] for x in L)
P('5c2a53c3 stump, vacant, unk-dead, total', (cn['Stump'], cn['Vacant tree pit'], cn['Unknown - Dead'], len(L)))
z0 = [x for x in L if x['Act_height'] == 0]
P('9310d50e zero, not stump', (len(z0), sum(x['Common_nam'] != 'Stump' for x in z0)))
P('d52e8a63 height>0, act>0', (sum(x['Height'] > 0 for x in L), sum(x['Act_height'] > 0 for x in L)))
h4 = [x['Act_height'] for x in L if x['Height'] == 4]
P('f5bf4d23 height 4 n, min, max', (len(h4), min(h4), max(h4)))
for f, v in (('Location', 'Foxrock-Carrickmines'), ('Location', 'Ballinteer-Marley'), ('Site_name', 'Weston Park')):
    a = [x['Act_height'] for x in L if (x[f] or '').strip() == v]
    P(f'DLR {f}={v} n, mean, positive n, positive mean', (len(a), round(mean(a), 4), sum(i > 0 for i in a), round(mean([i for i in a if i > 0]), 4)))
P('4e41abc3 other fields containing Weston Park', {f: sum('weston park' in (x[f] or '').lower() for x in L) for f in ('Tree_locn', 'Site_name', 'Location')})
nb = sum(not blank(x['Location']) for x in L)
P('2bbd6309 location nonblank, %', (nb, round(nb / len(L) * 100, 4)))
bl = [x for x in L if blank(x['Location'])]
P('5b0c8179 blank loc, site nonblank', (len(bl), sum(not blank(x['Site_name']) for x in bl)))
P('7357a6a2 site null, site blank', (sum(x['Site_name'] is None for x in L), sum(blank(x['Site_name']) for x in L)))
P('89bdc4d2 DLR distinct common_nam, blank labels', (len(cn), [(repr(k), v) for k, v in cn.items() if blank(k)]))
P('9d24effd age0, age0 act>=10, age0 stump', (sum(x['Age'] == 0 for x in L), sum(x['Age'] == 0 and x['Act_height'] >= 10 for x in L), sum(x['Age'] == 0 and x['Common_nam'] == 'Stump' for x in L)))
