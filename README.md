# sales-report-generator

CSV / Excel の売上データから、**月次PDFレポート**を自動生成するツール。
4ページ構成（サマリー / カテゴリ別売上 / 日次推移 / トップ商品）の PDF を1コマンドで出力します。

このリポジトリは **Claude Code で実装した業務自動化ツールのサンプル**です。

## デモ

```
$ python -m sales_report.cli sample_data/sales_2026_01.csv -o output/demo_report.pdf -t "2026年1月 売上レポート"
PDF generated: .../output/demo_report.pdf
  Period: 2026-01-01 - 2026-01-31
  Total revenue: ¥1,093,120
  Records: 218
```

[`output/demo_report.pdf`](output/demo_report.pdf) に生成されたサンプル PDF を同梱しています。

## できること

- CSV / Excel（xlsx, xls）の自動読み込み
- 必須カラムのバリデーション（不足時は分かりやすいエラー）
- 総売上・総数量・取扱商品数の集計
- カテゴリ別売上（棒グラフ）
- 日次売上推移（折れ線グラフ）
- トップN商品（テーブル）
- 日本語フォント自動適用（IPAexGothic）

## 入力フォーマット

CSV または Excel で、以下のカラムを含めてください：

| カラム名 | 型 | 例 |
| --- | --- | --- |
| `date` | 日付 | `2026-01-01` |
| `product` | 文字列 | `コーヒー豆200g` |
| `category` | 文字列 | `飲料` |
| `quantity` | 整数 | `3` |
| `unit_price` | 数値 | `1200` |

`revenue` は `quantity * unit_price` で自動計算されます。

## セットアップ

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 使い方

```bash
# 基本
PYTHONPATH=src python -m sales_report.cli path/to/sales.csv

# 出力先・タイトル指定
PYTHONPATH=src python -m sales_report.cli path/to/sales.csv \
    -o output/january.pdf \
    -t "2026年1月 売上レポート" \
    --top-n 10
```

オプション：

| オプション | デフォルト | 説明 |
| --- | --- | --- |
| `-o` / `--output` | `output/sales_report.pdf` | PDF 出力先 |
| `-t` / `--title` | `Sales Report` | レポートタイトル |
| `--top-n` | `5` | トップ商品の表示件数 |

## サンプルデータの再生成

```bash
PYTHONPATH=src python sample_data/generate_sample.py
```

ランダム生成のため毎回内容は変わります（シード固定済み）。

## テスト

```bash
PYTHONPATH=src python -m pytest tests/ -v
```

## ご依頼について

このサンプルをベースに、お客様の業務に合わせたカスタマイズが可能です：

- 入力フォーマット変更（任意のカラム名・複数ファイル対応）
- 集計軸の追加（地域別・担当者別など）
- グラフデザインのブランド合わせ
- Slack / メール自動配信化
- 定期実行設定（cron / launchd / GitHub Actions）

ココナラ・ランサーズでご相談いただけます。料金感は5,000円〜（簡単な改修）、15,000円〜（中規模ツール）が目安です。

## 技術スタック

- Python 3.10+
- pandas（集計）
- matplotlib（PDF生成）
- matplotlib-fontja（日本語フォント）

依存ライブラリは2つだけ、純Pythonで軽量です。

## ライセンス

MIT
