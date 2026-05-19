"""売上データの集計。"""
from __future__ import annotations

from dataclasses import dataclass

import pandas as pd


@dataclass
class SalesSummary:
    period_start: pd.Timestamp
    period_end: pd.Timestamp
    total_revenue: float
    total_quantity: int
    unique_products: int
    by_category: pd.DataFrame
    by_day: pd.DataFrame
    top_products: pd.DataFrame


def summarize(df: pd.DataFrame, top_n: int = 5) -> SalesSummary:
    by_category = (
        df.groupby("category", as_index=False)["revenue"]
        .sum()
        .sort_values("revenue", ascending=False)
    )

    by_day = (
        df.groupby(df["date"].dt.date, as_index=False)["revenue"]
        .sum()
        .rename(columns={"date": "day"})
    )
    by_day["day"] = pd.to_datetime(by_day["day"])

    top_products = (
        df.groupby("product", as_index=False)
        .agg(revenue=("revenue", "sum"), quantity=("quantity", "sum"))
        .sort_values("revenue", ascending=False)
        .head(top_n)
        .reset_index(drop=True)
    )

    return SalesSummary(
        period_start=df["date"].min(),
        period_end=df["date"].max(),
        total_revenue=float(df["revenue"].sum()),
        total_quantity=int(df["quantity"].sum()),
        unique_products=int(df["product"].nunique()),
        by_category=by_category,
        by_day=by_day,
        top_products=top_products,
    )
