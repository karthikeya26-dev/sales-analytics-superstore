import pandas as pd
import numpy as np
from datetime import datetime, timedelta

np.random.seed(42)

# ── GENERATE DATA ─────────────────────────────────────────
categories = {
    'Technology':      ['Laptops', 'Smartphones', 'Monitors', 'Tablets', 'Keyboards'],
    'Furniture':       ['Office Chairs', 'Desks', 'Bookcases', 'Tables', 'Sofas'],
    'Office Supplies': ['Binders', 'Paper', 'Pens', 'Staples', 'Envelopes'],
}
regions    = ['West', 'East', 'Central', 'South']
segments   = ['Consumer', 'Corporate', 'Home Office']
ship_modes = ['Standard Class', 'Second Class', 'First Class', 'Same Day']

rows = []
start = datetime(2021, 1, 1)

for i in range(2000):
    cat = np.random.choice(
        list(categories.keys()), p=[0.25, 0.30, 0.45]
    )
    sub    = np.random.choice(categories[cat])
    region = np.random.choice(regions, p=[0.31, 0.28, 0.22, 0.19])
    seg    = np.random.choice(segments, p=[0.52, 0.30, 0.18])
    order_date = start + timedelta(days=int(np.random.uniform(0, 1095)))

    if cat == 'Technology':
        price = np.random.uniform(150, 1800)
        qty   = np.random.randint(1, 4)
        margin = np.random.uniform(0.10, 0.28)
    elif cat == 'Furniture':
        price = np.random.uniform(80, 900)
        qty   = np.random.randint(1, 5)
        margin = np.random.uniform(0.04, 0.18)
    else:
        price = np.random.uniform(5, 120)
        qty   = np.random.randint(1, 20)
        margin = np.random.uniform(0.15, 0.35)

    discount = np.random.choice([0, 0.10, 0.20, 0.30], p=[0.5, 0.2, 0.2, 0.1])
    sales    = round(price * qty * (1 - discount), 2)
    profit   = round(sales * margin, 2)

    rows.append({
        'Order ID':     f'ORD-{2021 + i//700}-{100000 + i}',
        'Order Date':   order_date.strftime('%Y-%m-%d'),
        'Ship Mode':    np.random.choice(ship_modes),
        'Segment':      seg,
        'Region':       region,
        'Category':     cat,
        'Sub-Category': sub,
        'Sales':        sales,
        'Quantity':     qty,
        'Discount':     discount,
        'Profit':       profit,
    })

df = pd.DataFrame(rows)

# ── CLEAN DATA ────────────────────────────────────────────
df['Order Date'] = pd.to_datetime(df['Order Date'])
df.drop_duplicates(inplace=True)
df.dropna(inplace=True)

df.to_csv('superstore_sales.csv', index=False)
print("✅ Data generated and saved!")
print(f"   Rows: {len(df)}")
print(f"   Total Sales: ${df['Sales'].sum():,.0f}")
print(f"   Total Profit: ${df['Profit'].sum():,.0f}")