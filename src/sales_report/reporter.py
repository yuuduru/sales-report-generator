"""集計結果から PDF レポートを生成する。"""
from __future__ import annotations

from pathlib import Path

import matplotlib

try:
    import matplotlib_fontja  # noqa: F401  # 日本語フォント自動設定（IPAexGothic）
except ImportError:
    pass

import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.backends.backend_pdf import PdfPages  # noqa: E402

from .aggregator import SalesSummary  # noqa: E402

matplotlib.rcParams["pdf.fonttype"] = 42
matplotlib.rcParams["axes.unicode_minus"] = False


def _format_yen(value: float) -> str:
    return f"¥{value:,.0f}"


def _render_cover(pdf: PdfPages, summary: SalesSummary, title: str) -> None:
    fig, ax = plt.subplots(figsize=(8.27, 11.69))
    ax.axis("off")

    period = (
        f"{summary.period_start.strftime('%Y-%m-%d')} - "
        f"{summary.period_end.strftime('%Y-%m-%d')}"
    )

    lines = [
        (title, 24, "bold"),
        (period, 14, "normal"),
        ("", 10, "normal"),
        (f"Total Revenue: {_format_yen(summary.total_revenue)}", 16, "bold"),
        (f"Total Quantity: {summary.total_quantity:,}", 12, "normal"),
        (f"Unique Products: {summary.unique_products}", 12, "normal"),
    ]
    y = 0.85
    for text, size, weight in lines:
        ax.text(0.1, y, text, fontsize=size, fontweight=weight, transform=ax.transAxes)
        y -= 0.05

    pdf.savefig(fig)
    plt.close(fig)


def _render_by_category(pdf: PdfPages, summary: SalesSummary) -> None:
    fig, ax = plt.subplots(figsize=(8.27, 5.5))
    ax.bar(summary.by_category["category"], summary.by_category["revenue"], color="#4C7BD9")
    ax.set_title("Revenue by Category")
    ax.set_ylabel("Revenue (JPY)")
    ax.tick_params(axis="x", rotation=30)
    for tick in ax.get_xticklabels():
        tick.set_horizontalalignment("right")
    fig.tight_layout()
    pdf.savefig(fig)
    plt.close(fig)


def _render_by_day(pdf: PdfPages, summary: SalesSummary) -> None:
    fig, ax = plt.subplots(figsize=(8.27, 5.5))
    ax.plot(summary.by_day["day"], summary.by_day["revenue"], marker="o", color="#D97C4C")
    ax.set_title("Daily Revenue Trend")
    ax.set_ylabel("Revenue (JPY)")
    ax.grid(True, alpha=0.3)
    fig.autofmt_xdate()
    fig.tight_layout()
    pdf.savefig(fig)
    plt.close(fig)


def _render_top_products(pdf: PdfPages, summary: SalesSummary) -> None:
    fig, ax = plt.subplots(figsize=(8.27, 5.5))
    ax.axis("off")
    ax.set_title("Top Products", fontsize=14, fontweight="bold", loc="left")

    cell_text = []
    for _, row in summary.top_products.iterrows():
        cell_text.append([
            row["product"],
            f"{int(row['quantity']):,}",
            _format_yen(row["revenue"]),
        ])

    table = ax.table(
        cellText=cell_text,
        colLabels=["商品名", "数量", "売上"],
        cellLoc="left",
        loc="center",
    )
    table.auto_set_font_size(False)
    table.set_fontsize(11)
    table.scale(1, 1.6)
    font_family = matplotlib.rcParams.get("font.family")
    if isinstance(font_family, list):
        font_family = font_family[0] if font_family else None
    if font_family:
        for cell in table.get_celld().values():
            cell.get_text().set_fontfamily(font_family)
    pdf.savefig(fig)
    plt.close(fig)


def render_pdf(summary: SalesSummary, output_path: str | Path, title: str = "Sales Report") -> Path:
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with PdfPages(output_path) as pdf:
        _render_cover(pdf, summary, title)
        _render_by_category(pdf, summary)
        _render_by_day(pdf, summary)
        _render_top_products(pdf, summary)

    return output_path
