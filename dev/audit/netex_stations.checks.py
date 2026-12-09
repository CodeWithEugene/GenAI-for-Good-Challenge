import sys; sys.path.insert(0, '5.scripts')
import csv
import glob
import re

D = "2.data/sources/"
EQ = re.compile(r'<(?:Lift|Escalator|Travelator)Equipment id="([^"]+)"[^>]*status="([^"]*)"')
SP = re.compile(r'<StopPlace id="[^"]*?([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})')


def scan(pat, name):
    with open(glob.glob(D + "*" + name)[0], encoding="utf-8") as f:
        return pat.findall(f.read())


old, new = scan(EQ, "NeTEx_20261018.xml"), scan(EQ, "NeTEx_20261102.xml")
A, B = {i for i, _ in old}, {i for i, _ in new}
print("CHECK 1dc0217e ids old/new/added/gone:", len(A), len(B), len(B - A), len(A - B))
print("CHECK 15328645 statuses in new:", {s: sum(1 for _, x in new if x == s) for s in {x for _, x in new}})
xs = set(scan(SP, "NeTEx_20261102.xml"))
with open(glob.glob(D + "*passenger-stations.csv")[0], encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f, delimiter=";"))
cs = {r["Id_Gare"] for r in rows}
print("CHECK 11d58094 csv rows/distinct, xml stops, shared, csv-only, xml-only:",
      len(rows), len(cs), len(xs), len(cs & xs), len(cs - xs), len(xs - cs))
