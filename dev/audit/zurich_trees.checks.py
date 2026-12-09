import sys; sys.path.insert(0, '5.scripts')
import json
from mqa.families import _zurich_trees_data as D
from mqa.core import Sources, manifest

ids = [r["Source_ID"] for r in manifest().values() if r["Original_File"] in D.FAMILY_FILES]
S = Sources(ids)
reg, inv, crown = D.layer(S, D.REG), D.layer(S, D.INV), D.layer(S, D.CROWN)
bk = inv[inv["baumnummer"].str.startswith("BK_")]["baumnummer"].str[3:]
print("CHECK keys both/reg-only/inv-only:", len(set(bk) & set(reg["baumnummer"])), len(set(reg["baumnummer"]) - set(bk)), len(set(bk) - set(reg["baumnummer"])))
print("CHECK dup baumnummer reg/invBK:", reg["baumnummer"].duplicated().sum(), bk.duplicated().sum())
c2 = D.layer_lv95(S, D.CROWN)
print("CHECK invalid crown:", list(c2.loc[~c2.is_valid, "baumnummer"]))
print("CHECK strasse Irchel exact:", (reg["strasse"] == "Uni Irchel, Winterthurerstr. 190").sum())
sub = reg[reg["strasse"] == "Uni Irchel, Winterthurerstr. 190"]
print("CHECK Irchel top genus:", sub["baumgattunglat"].value_counts().head(3).to_dict())
print("CHECK quartier ausserhalb:", (reg["quartier"] == "ausserhalb Stadtgebiet").sum())
print("CHECK inv pflanzjahr null:", inv["pflanzjahr"].isna().sum())
print("CHECK crown areas SE-5521/WO-5718/WD-6294:", [round(float(c2[c2["baumnummer"] == k].geometry.area.iloc[0]), 4) for k in ("SE-5521", "WO-5718", "WD-6294")])
