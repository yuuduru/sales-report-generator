"""コマンドラインエントリポイント。"""
from __future__ import annotations

import argparse
from pathlib import Path

from .aggregator import summarize
from .loader import load_sales
from .reporter import render_pdf


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Generate a sales PDF report from a CSV / Excel file."
    )
    parser.add_argument("input", type=Path, help="Path to CSV or Excel file.")
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=Path("output/sales_report.pdf"),
        help="Output PDF path (default: output/sales_report.pdf).",
    )
    parser.add_argument(
        "-t",
        "--title",
        default="Sales Report",
        help="Report title (default: 'Sales Report').",
    )
    parser.add_argument(
        "--top-n",
        type=int,
        default=5,
        help="Number of top products to include (default: 5).",
    )

    args = parser.parse_args(argv)

    df = load_sales(args.input)
    summary = summarize(df, top_n=args.top_n)
    out = render_pdf(summary, args.output, title=args.title)

    print(f"PDF generated: {out.resolve()}")
    print(f"  Period: {summary.period_start.date()} - {summary.period_end.date()}")
    print(f"  Total revenue: ¥{summary.total_revenue:,.0f}")
    print(f"  Records: {len(df):,}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
