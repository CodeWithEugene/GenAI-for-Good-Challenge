import sys; sys.path.insert(0, '5.scripts')
import glob
import openpyxl

E = glob.glob('2.data/sources/SRC_2c00a653a45a__*.xlsx')[0]
F = glob.glob('2.data/sources/SRC_023c01f251ef__*.xlsx')[0]
ws = openpyxl.load_workbook(E, data_only=True).worksheets[0]
fs = openpyxl.load_workbook(F, data_only=True).worksheets[0]
row = {str(c.value).strip(): c.row for c in ws['A'] if c.value is not None and c.row > 1}
v = lambda lab, col: ws[f'{col}{row[lab]}'].value
print('CHECK hdr utility header:', [c.value for c in ws[1]])
print('CHECK hdr fbe header:', [c.value for c in fs[1]])
print('CHECK fbe rows:', [(r[0].row, r[0].value, r[1].value, r[1].number_format) for r in fs.iter_rows(min_row=2) if r[0].value])
print('CHECK rows populated:', len(row), 'first', min(row, key=row.get), 'last', max(row, key=row.get), 'max_row', ws.max_row, 'dims', ws.dimensions)
print('CHECK tail cells below last row:', [c.coordinate for r in ws.iter_rows(min_row=max(row.values()) + 1) for c in r if c.value is not None])
print('CHECK 1978/1979 row:', [c.value for c in ws[row['1978/1979']]])
print('CHECK 1997/1998 kva:', v('1996/1997', 'B'), v('1997/1998', 'B'), v('1997/1998', 'C'))
mx = lambda col: max(row, key=lambda l: v(l, col) or -1)
print('CHECK max kva:', mx('B'), v(mx('B'), 'B'), 'max sold:', mx('D'), v(mx('D'), 'D'))
cust = lambda a, b: (v(b, 'K') / v(a, 'K') - 1) * 100
sold = lambda a, b: (v(b, 'D') / v(a, 'D') - 1) * 100
print('CHECK 07/08->18/19 cust %, sold %:', round(cust('2007/2008', '2018/2019'), 4), round(sold('2007/2008', '2018/2019'), 4))
print('CHECK 14/15->15/16 sold %, purch %, loss pp:', round(sold('2014/2015', '2015/2016'), 4),
      round((v('2015/2016', 'F') / v('2014/2015', 'F') - 1) * 100, 4), round((v('2015/2016', 'H') - v('2014/2015', 'H')) * 100, 4))
labs = [f'{y}/{y + 1}' for y in range(2014, 2019)]
P, S = sum(v(l, 'F') for l in labs), sum(v(l, 'D') for l in labs)
print('CHECK pooled loss, simple avg:', round((P - S) / P * 100, 4), round(sum(v(l, 'H') for l in labs) / 5 * 100, 4))
l = '2018/2019'
print('CHECK 18/19 gap GWh, %:', round((v(l, 'F') - v(l, 'D')) / 1e6, 2), round((v(l, 'F') - v(l, 'D')) / v(l, 'F') * 100, 4), 'per acct', round(v(l, 'D') / v(l, 'K'), 4))
print('CHECK 09/10 loss recompute, published:', round((v('2009/2010', 'F') - v('2009/2010', 'D')) / v('2009/2010', 'F') * 100, 4), v('2009/2010', 'H'))
print('CHECK P=S*PF 18/19:', round(v(l, 'B') * v(l, 'I'), 2), 'S*8760*LF/1e6:', round(v(l, 'B') * 8760 * v(l, 'J') / 1e6, 2))
print('CHECK screen (loss>7%, cust>=700000):', [x for x in row if v(x, 'H') is not None and v(x, 'H') > 0.07 and v(x, 'K') is not None and v(x, 'K') >= 700000])
