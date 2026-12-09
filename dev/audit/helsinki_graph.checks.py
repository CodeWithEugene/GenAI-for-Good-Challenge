import sys; sys.path.insert(0, '5.scripts')
import glob
import statistics
from collections import Counter

from mqa.families._helsinki_graph_data import con, label_records, node, surfaces, osm_tags

path = glob.glob('2.data/sources/SRC_022c9f4ad7d0__helsinki_graph.sqlite')[0]
db = con(path)
B = label_records(path, 'Building')
print('CHECK 3fb0 buildings, distinct normalised ids:', len(B), len({p.get('source_gml_id') or p['id'] for _, p in B}))
print('CHECK 3fb0 distinct plain id, distinct source_gml_id-or-id from original_id:',
      len({p['id'] for _, p in B}), len({o.split('__')[0] for o, _ in B}))
h = [float(p['measured_height']) for _, p in B if p.get('measured_height') not in (None, '')]
print('CHECK 6a45 mean height, n, zero-valued:', round(statistics.fmean(h), 4), len(h), sum(x == 0 for x in h))
ds = json_ds = db.execute("SELECT properties_json FROM nodes WHERE labels_json='[\"Dataset\"]'").fetchone()[0]
import json
ds = json.loads(ds)
bs = [p for _, p in B]
xy = sum(ds['bbox_min_x'] <= p['bbox_min_x'] and p['bbox_max_x'] <= ds['bbox_max_x'] and ds['bbox_min_y'] <= p['bbox_min_y']
         and p['bbox_max_y'] <= ds['bbox_max_y'] for p in bs)
xyz = sum(ds['bbox_min_z'] <= p['bbox_min_z'] and p['bbox_max_z'] <= ds['bbox_max_z'] for p in bs
          if ds['bbox_min_x'] <= p['bbox_min_x'] and p['bbox_max_x'] <= ds['bbox_max_x'] and ds['bbox_min_y'] <= p['bbox_min_y']
          and p['bbox_max_y'] <= ds['bbox_max_y'])
print('CHECK eb20 buildings inside dataset bbox xy, xy+z:', xy, xyz)
nd = node(db, 'BID_ec83e3e5-4449-4167-9ea7-b01faf28d2bf')
for lod in (None, '2'):
    ss = surfaces(db, nd[0], 'RoofSurface', lod)
    print('CHECK fa50 roof lod', lod, 'n, area3d, plan, tilts:', len(ss), [round(s['area3d'], 4) for s in ss],
          [round(s['plan'], 4) for s in ss], [round(s['tilt'], 4) for s in ss])
print('CHECK fa50 surface types/lods of building:',
      Counter((s['props'].get('surface_type'), s['props'].get('lod')) for s in surfaces(db, nd[0])))
veg = label_records(path, 'OsmVegetation')
print('CHECK 714c natural=tree under any label via other_tags:',
      sum(1 for lab in ('OsmFurniture',) for _, p in label_records(path, lab) if osm_tags(p).get('natural') == 'tree'))
rd = label_records(path, 'OsmRoad')
names = Counter(p['name'] for _, p in rd if p.get('osm_type') == 'way' and p.get('name'))
print('CHECK 19aa top way names:', names.most_common(3))
print('CHECK b7a8 street_lamp node records:', sum(1 for _, p in rd if p.get('osm_type') == 'node'
                                                  and osm_tags(p).get('highway') == 'street_lamp'))
