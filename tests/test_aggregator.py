from __future__ import annotations

import pandas as pd

from sales_report.aggregator import summarize


def _sample_df() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "date": pd.to_datetime(
                ["2026-01-01", "2026-01-01", "2026-01-02", "2026-01-03"]
            ),
            "product": ["A", "B", "A", "C"],
            "category": ["X", "Y", "X", "Y"],
            "quantity": [2, 1, 3, 5],
            "unit_price": [100, 200, 100, 300],
            "revenue": [200, 200, 300, 1500],
        }
    )


def test_summarize_totals() -> None:
    df = _sample_df()
    s = summarize(df)
    assert s.total_revenue == 2200
    assert s.total_quantity == 11
    assert s.unique_products == 3


def test_top_products_order() -> None:
    df = _sample_df()
    s = summarize(df, top_n=2)
    assert list(s.top_products["product"]) == ["C", "A"]


def test_by_category_sorted_desc() -> None:
    df = _sample_df()
    s = summarize(df)
    revenues = list(s.by_category["revenue"])
    assert revenues == sorted(revenues, reverse=True)
