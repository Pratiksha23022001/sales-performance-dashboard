"""Load raw CSV into SQLite, clean with SQL, validate, export KPIs and preview charts."""
import re
import sqlite3
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA, SQL, IMG = ROOT / "data", ROOT / "sql", ROOT / "images"

con = sqlite3.connect(":memory:")
raw = pd.read_csv(DATA / "sales_raw.csv")
raw.to_sql("sales_raw", con, index=False)
con.executescript((SQL / "01_clean.sql").read_text())
clean = pd.read_sql("SELECT * FROM sales_clean", con)

# Validation
assert clean.order_id.is_unique, "duplicate order_id"
assert not clean.isna().any().any(), "nulls remain"
assert set(clean.region) == {"North", "South", "East", "West"}, "bad region"
assert (clean.sales > 0).all() and (clean.quantity > 0).all(), "non-positive values"
duplicates = int(raw.order_id.duplicated().sum())
missing = len(raw) - duplicates - len(clean)
print(f"raw={len(raw)} duplicates={duplicates} missing_sales={missing} clean={len(clean)}")

clean.to_csv(DATA / "sales_clean.csv", index=False)

results = {}
for block in re.split(r"-- name: ", (SQL / "02_kpis.sql").read_text())[1:]:
    name, query = block.split("\n", 1)
    results[name] = pd.read_sql(query, con)
    results[name].to_csv(DATA / f"kpi_{name}.csv", index=False)
    if name != "monthly_trend":
        print(f"\n{name}\n{results[name].to_string(index=False)}")

fig, axes = plt.subplots(1, 3, figsize=(15, 4))
m = results["monthly_trend"]
axes[0].plot(pd.to_datetime(m.month), m.revenue / 1e6)
axes[0].set_title("Monthly revenue (INR million)")
axes[0].tick_params(axis="x", rotation=45)
r = results["regional_sales"]
axes[1].bar(r.region, r.revenue / 1e6)
axes[1].set_title("Revenue by region (INR million)")
d = results["discount_impact"]
axes[2].bar((d.discount * 100).astype(int).astype(str) + "%", d.margin_pct)
axes[2].axhline(0, color="black", linewidth=0.8)
axes[2].set_title("Profit margin % by discount")
fig.tight_layout()
fig.savefig(IMG / "preview.png", dpi=120)
