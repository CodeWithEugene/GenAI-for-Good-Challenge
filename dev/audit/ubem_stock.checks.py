import sys; sys.path.insert(0, '5.scripts')
import math
import pandas as pd
from mqa.core import DATA, manifest
from mqa.families import _ubem_stock_data as D

path = next(str(p) for p in (DATA / "sources").glob("*urban_building_stock_datasets_21022024.csv"))
df = pd.read_csv(path, float_precision="round_trip", dtype={"Weather_File": str}, low_memory=False)
n = len(df)
print(f"CHECK rows data rows: {n}; raw lines: {D.file_lines(path)}")
h = df["HVAC_Efficiency"]
print(f"CHECK ee1d88fb hvac min/max/below0.45/above4: {h.min()} {h.max()} {(h < 0.45).sum()} {(h > 4).sum()}")
s = df[(df.Weather_File == "Historical") & (df.Building_Type == "Terraced") & (df.Renewable_Energy_Usage == "Yes")
       & (h >= 3.5) & (df["Wall_Insulation_U-Value"] <= 0.35)]
print(f"CHECK shortlist count: {len(s)}; HVAC>4: {(s.HVAC_Efficiency > 4).sum()}; kept: {(s.HVAC_Efficiency <= 4).sum()}")
e = s.assign(line=s.index + 2).sort_values(["Energy_Use_Intensity", "line"])
print(f"CHECK shortlist lowest EUI line/value: {int(e.iloc[0].line)} {e.iloc[0].Energy_Use_Intensity!r}")
r = e.assign(r2=e.Energy_Use_Intensity.round(2)).sort_values(["r2", "line"])
print(f"CHECK 36th full vs rounded line: {int(e.iloc[35].line)} vs {int(r.iloc[35].line)}; "
      f"EUI {e.iloc[35].Energy_Use_Intensity!r} vs {r.iloc[35].Energy_Use_Intensity!r}")
ok = (df.Simple_Building_Energy_Rating == df.Building_Energy_Rating.str[0]).sum()
print(f"CHECK 675135cc rating agree/disagree: {ok} / {n - ok}")
w = df.Weather_File.value_counts()
print(f"CHECK weather counts: {dict(w)}; all-row mean {df.Energy_Use_Intensity.mean()!r}; "
      f"equal-weight {df.groupby('Weather_File').Energy_Use_Intensity.mean().mean()!r}")
hist = df[df.Weather_File == "Historical"].groupby("Renewable_Energy_Usage").Energy_Use_Intensity.agg(["mean", "count"])
print(f"CHECK cd0ab38e historical renewable No/Yes: {hist.to_dict()}")
print(f"CHECK area distinct: {df.Total_Building_Area.nunique()}; PV min/max {df.Photovoltaic_Power.min()} {df.Photovoltaic_Power.max()}")
print(f"CHECK heating sum max gap: {(df.Heating_Energy + df.Water_Systems_Energy - df.Total_Heating_Energy).abs().max():.4f}")
print(f"CHECK val(np.float64(0.0)): {D.val(df.Photovoltaic_Power.min())!r}")
