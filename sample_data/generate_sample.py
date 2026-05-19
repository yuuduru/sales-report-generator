"""動作確認用のサンプルCSVを生成する。"""
from __future__ import annotations

import random
from pathlib import Path

import pandas as pd

random.seed(42)

PRODUCTS = [
    ("コーヒー豆200g", "飲料", 1200),
    ("ドリッパー", "器具", 2800),
    ("マグカップ", "器具", 1500),
    ("ペーパーフィルター", "消耗品", 480),
    ("茶葉100g", "飲料", 980),
    ("ティーポット", "器具", 3200),
    ("ステンレスボトル", "器具", 2400),
    ("お菓子セット", "食品", 1800),
]

rows = []
for day in pd.date_range("2026-01-01", "2026-01-31"):
    for _ in range(random.randint(3, 12)):
        product, category, price = random.choice(PRODUCTS)
        rows.append(
            {
                "date": day.date().isoformat(),
                "product": product,
                "category": category,
                "quantity": random.randint(1, 5),
                "unit_price": price,
            }
        )

df = pd.DataFrame(rows)
out = Path(__file__).parent / "sales_2026_01.csv"
df.to_csv(out, index=False)
print(f"Wrote {len(df)} rows to {out}")
