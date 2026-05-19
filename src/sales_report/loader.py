"""CSV / Excel から売上データを読み込む。"""
from __future__ import annotations

from pathlib import Path

import pandas as pd

REQUIRED_COLUMNS = {"date", "product", "category", "quantity", "unit_price"}


def load_sales(path: str | Path) -> pd.DataFrame:
    path = Path(path)
    if path.suffix.lower() in {".xlsx", ".xls"}:
        df = pd.read_excel(path)
    else:
        df = pd.read_csv(path)

    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(
            f"必須カラムが不足しています: {sorted(missing)}. "
            f"必要なカラム: {sorted(REQUIRED_COLUMNS)}"
        )

    df["date"] = pd.to_datetime(df["date"])
    df["quantity"] = pd.to_numeric(df["quantity"])
    df["unit_price"] = pd.to_numeric(df["unit_price"])
    df["revenue"] = df["quantity"] * df["unit_price"]
    return df
