import sys; sys.path.insert(0, '5.scripts')
import glob
import pandas as pd

h = pd.read_csv(glob.glob('2.data/sources/SRC_9653e8986c3b__hour.csv')[0])
d = pd.read_csv(glob.glob('2.data/sources/SRC_7824dbf4af25__day.csv')[0])
per = h.groupby('dteday').size().reindex(d.dteday, fill_value=0)
print('CHECK 30fe1345 affected dates, absent pairs:', int((per < 24).sum()), int((24 - per).sum()))
print('CHECK 30fe1345 blank cells hour/day:', int(h.isna().sum().sum()), int(d.isna().sum().sum()))
print('CHECK 7ed885b2 min daily cnt:', d.loc[d.cnt.idxmin(), ['dteday', 'cnt', 'casual', 'registered']].tolist(), 'hour min cnt', int(h.cnt.min()))
print('CHECK 25f916dc weathersit4 rows, mean cnt:', int((h.weathersit == 4).sum()), round(h[h.weathersit == 4].cnt.mean(), 2))
for w in (0, 1):
    m = h[h.workingday == w].groupby('hr').cnt.agg(['mean', 'size']).sort_values('mean', ascending=False)
    print('CHECK 475a06f0 top hour workingday', w, int(m.index[0]), round(m.iloc[0]['mean'], 2), int(m.iloc[0]['size']))
r17 = h[(h.workingday == 1) & (h.hr == 17)]
print('CHECK f35043c9 hr17 rows, sum, working dates:', len(r17), int(r17.cnt.sum()), int((d.workingday == 1).sum()))
print('CHECK 4fa4902f mean daily cnt wd0/wd1:', round(d[d.workingday == 0].cnt.mean(), 2), round(d[d.workingday == 1].cnt.mean(), 2))
print('CHECK 8bf7bd6f top month 2012:', d[d.yr == 1].groupby('mnth').cnt.sum().idxmax(), int(d[d.yr == 1].groupby('mnth').cnt.sum().max()))
print('CHECK 20abdd42 annual cnt:', d.groupby('yr').cnt.sum().tolist())
print('CHECK 29d5566f date mismatches:', int((h.groupby('dteday').cnt.sum().reindex(d.dteday, fill_value=0).values != d.cnt.values).sum()))
