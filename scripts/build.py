"""Build the data/ tables from DEFRA's archived AURN annual summaries and site metadata.

Needs pyreadr and pandas: pip install pyreadr pandas
"""
from pathlib import Path
import pandas as pd
import pyreadr

ROOT = Path(__file__).resolve().parent.parent
A = ROOT / "archive"
YEARS = range(2005, 2026)
MIN_CAPTURE = 0.75  # DEFRA's usual threshold for a valid annual mean
POLLUTANTS = {"NO2": "no2", "PM2.5": "pm25", "PM10": "pm10", "O3": "o3"}

meta = pyreadr.read_r(A / "AURN_metadata.RData")["AURN_metadata"]
sites = (meta.groupby("site_id")
         .agg(site_name=("site_name", "first"), location_type=("location_type", "first"),
              zone=("zone", "first"), agglomeration=("agglomeration", "first"),
              local_authority=("local_authority", "first"),
              latitude=("latitude", "first"), longitude=("longitude", "first"))
         .reset_index().rename(columns={"site_id": "site_code"}))

frames = []
for y in YEARS:
    a = pyreadr.read_r(A / f"summary_annual_AURN_{y}.rds")[None]
    assert (a["Year"].astype(int) == y).all(), y
    keep = {"Year": "year", "code": "site_code"}
    for src, dst in POLLUTANTS.items():
        keep[f"{src}.mean"] = f"{dst}_mean"
        keep[f"{src}.capture"] = f"{dst}_capture"
    frames.append(a[list(keep)].rename(columns=keep))
annual = pd.concat(frames)
annual["year"] = annual["year"].astype(int)
means = [f"{p}_mean" for p in POLLUTANTS.values()]
annual = annual.dropna(subset=means, how="all")
missing = set(annual.site_code) - set(sites.site_code)
assert not missing, missing
annual = annual.merge(sites[["site_code", "site_name", "location_type", "zone"]], on="site_code")
for p in POLLUTANTS.values():
    annual[f"{p}_mean"] = annual[f"{p}_mean"].round(1)
    annual[f"{p}_capture"] = (annual[f"{p}_capture"] * 100).round(1)
cols = ["year", "site_code", "site_name", "location_type", "zone"] + [c for p in POLLUTANTS.values() for c in (f"{p}_mean", f"{p}_capture")]
annual = annual[cols].sort_values(["site_code", "year"])
assert not annual.duplicated(["year", "site_code"]).any()
(ROOT / "data").mkdir(exist_ok=True)
annual.to_csv(ROOT / "data/site-annual-means.csv", index=False)

span = annual.groupby("site_code")["year"].agg(first_year="min", last_year="max").reset_index()
sites = sites.merge(span, on="site_code")
sites["latitude"] = sites["latitude"].round(5)
sites["longitude"] = sites["longitude"].round(5)
sites.sort_values("site_code").to_csv(ROOT / "data/sites.csv", index=False)

print(len(annual), "site-years;", len(sites), "sites")
