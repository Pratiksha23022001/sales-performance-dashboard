"""Create a synthetic sales dataset with a few deliberate quality problems."""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
rng = np.random.default_rng(42)

PRODUCTS = {  # product: (category, list price, cost ratio)
    "Laptop": ("Technology", 55000, 0.82), "Monitor": ("Technology", 14000, 0.76),
    "Printer": ("Technology", 11000, 0.80), "Office Chair": ("Furniture", 7500, 0.68),
    "Desk": ("Furniture", 12000, 0.72), "Paper Pack": ("Office Supplies", 350, 0.60),
    "Pen Set": ("Office Supplies", 220, 0.55),
}
REGIONS = ["North", "South", "East", "West"]

n = 5000
dates = pd.date_range("2024-01-01", "2025-12-31")
weights = np.where(dates.month.isin([10, 11, 12]), 1.6, 1.0) * np.where(dates.year == 2025, 1.15, 1.0)
product = rng.choice(list(PRODUCTS), n)
price = np.array([PRODUCTS[p][1] for p in product])
quantity = rng.integers(1, 8, n)
discount = rng.choice([0, 0.05, 0.10, 0.20, 0.30], n, p=[0.4, 0.2, 0.2, 0.12, 0.08])
sales = (price * quantity * (1 - discount)).round(2)
cost = (price * quantity * np.array([PRODUCTS[p][2] for p in product])).round(2)

df = pd.DataFrame({
    "order_id": [f"ORD{i:05d}" for i in range(1, n + 1)],
    "order_date": pd.Series(rng.choice(dates, n, p=weights / weights.sum())).dt.strftime("%Y-%m-%d"),
    "region": rng.choice(REGIONS, n, p=[0.27, 0.23, 0.18, 0.32]),
    "category": [PRODUCTS[p][0] for p in product],
    "product": product, "quantity": quantity, "discount": discount,
    "sales": sales, "cost": cost,
})

# Deliberate defects for the cleaning step to catch
df.loc[rng.choice(n, 60, replace=False), "region"] = "  west "
df.loc[rng.choice(n, 25, replace=False), "sales"] = np.nan
df = pd.concat([df, df.sample(40, random_state=1)], ignore_index=True)

df.to_csv(ROOT / "data" / "sales_raw.csv", index=False)
print(f"Wrote {len(df)} rows")
