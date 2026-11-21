"""HSY Helsinki-region energy consumption workbook (Train family).

Sheet Tulokset holds stacked blocks. Each block starts with a header row (column A = area,
then year columns) followed by category rows and a Yhteensä (total) row. Columns B.. hold GWh,
a second column group holds kWh per resident. Stored values carry more decimals than displayed.
"""
import re

import openpyxl

from ..core import Question, Retrieval, Sources, fmt, norm

FILE = "Paakaupunkiseudun_energiankulutus_1990_ja_2000-2024.xlsx"
SHEET = "Tulokset"
AREAS = {"PKS": r"metropolitan|capital region|pks|region as a whole|helsinki region",
         "Helsinki": r"helsinki(?! region)", "Espoo": r"espoo", "Vantaa": r"vantaa", "Kauniainen": r"kauniainen"}
LABELS = {"Kaukolämpö": "district heating", "Öljylämmitys": "oil heating", "Sähkölämmitys": "electric heating",
          "Kulutussähkö": "consumer electricity", "Liikenne": "transport",
          "Teollisuus ja työkoneet": "industry and machinery", "Yhteensä": "total",
          "Asuminen": "residential (housing)", "Palvelut": "services", "Teollisuus": "industry"}


def match(q: Question) -> bool:
    return Sources(q.source_ids).has(FILE)


def _blocks(ws):
    """[(area, kind, header_row, {group: {year: col}}, [(row, label)])], kind = 'fuel' or 'sector'."""
    out, cur = [], None
    for row in ws.iter_rows(min_row=1, max_row=ws.max_row):
        a, b = row[0].value, row[1].value
        if isinstance(a, str) and isinstance(b, (int, float)) and 1900 < b < 2100:
            groups, g = {}, 0
            for c in row[1:]:
                if isinstance(c.value, (int, float)) and 1900 < c.value < 2100:
                    groups.setdefault(g, {})[int(c.value)] = c.column_letter
                elif groups.get(g):
                    g += 1
            cur = [a.strip(), None, row[0].row, groups, []]
            out.append(cur)
        elif cur and isinstance(a, str) and isinstance(b, (int, float)):
            cur[4].append((row[0].row, a.strip()))
        elif cur and a is None:
            cur = None
    for blk in out:
        blk[1] = "sector" if any(lbl == "Asuminen" for _, lbl in blk[4]) else "fuel"
    return out


def retrieve(q: Question, S: Sources, R: Retrieval) -> None:
    sid = S.sid(FILE)
    ws = openpyxl.load_workbook(S.path(FILE), data_only=True)[SHEET]
    text = norm(q.question)
    areas = [a for a, pat in AREAS.items() if re.search(pat, text)] or list(AREAS)
    years = sorted({int(y) for y in re.findall(r"\b(19\d\d|20\d\d)\b", text)})
    per_capita = bool(re.search(r"per (capita|resident|inhabitant|person)", text))
    blocks = [b for b in _blocks(ws) if b[0] in areas]
    if not years and blocks:
        years = sorted(blocks[0][3][0])[-2:]
    unit = "kWh per resident" if per_capita else "GWh"
    for area, kind, hrow, groups, rows in blocks:
        cols = groups.get(1 if per_capita else 0, {})
        ys = [y for y in years if y in cols]
        if not ys:
            continue
        total_row = next((r for r, lbl in rows if lbl == "Yhteensä"), None)
        lines = []
        for r, lbl in rows:
            vals = {y: ws[f"{cols[y]}{r}"].value for y in ys}
            cells = []
            for y in ys:
                tag = R.ev(sid, f"sheet {SHEET}, cell {cols[y]}{r}",
                           f"{area} {LABELS.get(lbl, lbl)} {y} = {fmt(vals[y])} {unit}", tag=f"{cols[y]}{r}")
                cells.append(f"{y}: {vals[y]!r} [{tag}]")
            line = f"{lbl} ({LABELS.get(lbl, lbl)}): " + "; ".join(cells)
            if len(ys) == 2 and all(isinstance(vals[y], (int, float)) for y in ys):
                a, b = vals[ys[0]], vals[ys[1]]
                line += f"; change {ys[0]}->{ys[1]} = {fmt(b - a)} {unit} ({fmt((b - a) / a * 100)}%)"
            if total_row and r != total_row:
                shares = [f"{y}: {fmt(vals[y] / ws[f'{cols[y]}{total_row}'].value * 100)}%" for y in ys]
                line += "; share of area total " + ", ".join(shares)
            lines.append(line)
        R.fact(f"{area}, breakdown by {'sector' if kind == 'sector' else 'energy type'}, stored cell values in {unit} "
               f"(header row {hrow}):\n  " + "\n  ".join(lines))
    R.note("Stored cell values carry decimals; the workbook display format rounds them to whole numbers. "
           "PKS = Pääkaupunkiseutu, the Helsinki metropolitan area (Helsinki, Espoo, Vantaa, Kauniainen).")
    R.note("Sheet Tulokset note (cell D1): for heating, year-to-year variation in consumption is smoothed "
           "with a five-year moving average.")
