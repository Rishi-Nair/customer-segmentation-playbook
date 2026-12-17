"""
RFM customer segmentation on the UCI Online Retail dataset.

Pipeline:
  1. Download (once) and load the raw transactions.
  2. Clean: drop cancellations, returns, missing customers, bad prices.
  3. Build an RFM table per customer (Recency, Frequency, Monetary).
  4. Score each dimension 1-5 by quintile and map scores to named segments.
  5. Summarise segments and save charts + CSVs to outputs/.

Run:  python src/rfm.py
"""

from __future__ import annotations

import io
import urllib.request
import zipfile
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
OUT_DIR = ROOT / "outputs"
RAW_FILE = DATA_DIR / "online_retail.xlsx"
DATA_URL = "https://archive.ics.uci.edu/static/public/352/online+retail.zip"

# Segment rules on (R score, FM score). Order matters: first match wins.
# FM score = rounded mean of Frequency and Monetary scores.
SEGMENT_RULES = [
    ("Champions",          lambda r, fm: r >= 4 and fm >= 4),
    ("Loyal",              lambda r, fm: r >= 3 and fm >= 4),
    ("Potential Loyalist", lambda r, fm: r >= 4 and fm >= 2),
    ("New Customers",      lambda r, fm: r >= 4 and fm < 2),
    ("Needs Attention",    lambda r, fm: r == 3 and fm >= 2),
    ("At Risk",            lambda r, fm: r <= 2 and fm >= 4),
    ("About to Sleep",     lambda r, fm: r == 3 and fm < 2),
    ("Hibernating",        lambda r, fm: r == 2),
    ("Lost",               lambda r, fm: True),
]

SEGMENT_ORDER = [name for name, _ in SEGMENT_RULES]


def download_data() -> None:
    if RAW_FILE.exists():
        return
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    print(f"Downloading dataset from {DATA_URL} ...")
    with urllib.request.urlopen(DATA_URL) as resp:
        payload = resp.read()
    with zipfile.ZipFile(io.BytesIO(payload)) as zf:
        name = next(n for n in zf.namelist() if n.lower().endswith(".xlsx"))
        RAW_FILE.write_bytes(zf.read(name))


def load_and_clean() -> pd.DataFrame:
    df = pd.read_excel(RAW_FILE, dtype={"InvoiceNo": str, "StockCode": str})
    n_raw = len(df)
    df = df.dropna(subset=["CustomerID"])
    df = df[~df["InvoiceNo"].str.startswith("C")]          # cancellations
    df = df[(df["Quantity"] > 0) & (df["UnitPrice"] > 0)]   # returns / bad rows
    df = df.drop_duplicates()
    df["CustomerID"] = df["CustomerID"].astype(int)
    df["Revenue"] = df["Quantity"] * df["UnitPrice"]
    print(f"Rows: {n_raw:,} raw -> {len(df):,} clean "
          f"({df['CustomerID'].nunique():,} customers)")
    return df


def build_rfm(df: pd.DataFrame) -> pd.DataFrame:
    snapshot = df["InvoiceDate"].max() + pd.Timedelta(days=1)
    rfm = df.groupby("CustomerID").agg(
        Recency=("InvoiceDate", lambda d: (snapshot - d.max()).days),
        Frequency=("InvoiceNo", "nunique"),
        Monetary=("Revenue", "sum"),
        Country=("Country", "first"),
    )
    # Quintile scores. rank(method="first") breaks ties so qcut gets 5 bins.
    rfm["R"] = pd.qcut(rfm["Recency"].rank(method="first"), 5, labels=[5, 4, 3, 2, 1]).astype(int)
    rfm["F"] = pd.qcut(rfm["Frequency"].rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int)
    rfm["M"] = pd.qcut(rfm["Monetary"].rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int)
    rfm["FM"] = ((rfm["F"] + rfm["M"]) / 2).round().astype(int)
    rfm["Segment"] = [
        next(name for name, rule in SEGMENT_RULES if rule(r, fm))
        for r, fm in zip(rfm["R"], rfm["FM"])
    ]
    return rfm


def summarise(rfm: pd.DataFrame) -> pd.DataFrame:
    total_rev = rfm["Monetary"].sum()
    s = rfm.groupby("Segment").agg(
        Customers=("Monetary", "size"),
        AvgRecencyDays=("Recency", "mean"),
        AvgOrders=("Frequency", "mean"),
        AvgSpend=("Monetary", "mean"),
        Revenue=("Monetary", "sum"),
    )
    s["PctCustomers"] = 100 * s["Customers"] / s["Customers"].sum()
    s["PctRevenue"] = 100 * s["Revenue"] / total_rev
    s = s.reindex([x for x in SEGMENT_ORDER if x in s.index])
    return s.round(1)


def plot(rfm: pd.DataFrame, summary: pd.DataFrame) -> None:
    OUT_DIR.mkdir(exist_ok=True)
    plt.rcParams.update({"figure.dpi": 130, "axes.spines.top": False, "axes.spines.right": False})

    # 1. Share of customers vs share of revenue per segment
    fig, ax = plt.subplots(figsize=(9, 5))
    y = range(len(summary))
    ax.barh([i + 0.2 for i in y], summary["PctCustomers"], height=0.4, label="% of customers", color="#9db4c0")
    ax.barh([i - 0.2 for i in y], summary["PctRevenue"], height=0.4, label="% of revenue", color="#2f5d62")
    ax.set_yticks(list(y), summary.index)
    ax.invert_yaxis()
    ax.set_xlabel("%")
    ax.set_title("Who drives revenue: customer share vs revenue share by segment")
    ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(OUT_DIR / "segment_share.png")
    plt.close(fig)

    # 2. R x FM heatmap of customer counts
    grid = rfm.pivot_table(index="R", columns="FM", values="Monetary", aggfunc="size", fill_value=0)
    grid = grid.sort_index(ascending=False)
    fig, ax = plt.subplots(figsize=(6, 5))
    im = ax.imshow(grid.values, cmap="Blues")
    ax.set_xticks(range(grid.shape[1]), grid.columns)
    ax.set_yticks(range(grid.shape[0]), grid.index)
    ax.set_xlabel("Frequency + Monetary score")
    ax.set_ylabel("Recency score (5 = most recent)")
    ax.set_title("Customers by RFM score")
    for i in range(grid.shape[0]):
        for j in range(grid.shape[1]):
            v = grid.values[i, j]
            ax.text(j, i, v, ha="center", va="center",
                    color="white" if v > grid.values.max() / 2 else "black", fontsize=9)
    fig.colorbar(im, ax=ax, shrink=0.8)
    fig.tight_layout()
    fig.savefig(OUT_DIR / "rfm_heatmap.png")
    plt.close(fig)


def main() -> None:
    download_data()
    df = load_and_clean()
    rfm = build_rfm(df)
    summary = summarise(rfm)
    OUT_DIR.mkdir(exist_ok=True)
    rfm.to_csv(OUT_DIR / "customer_segments.csv")
    summary.to_csv(OUT_DIR / "segment_summary.csv")
    plot(rfm, summary)
    print(summary.to_string())


if __name__ == "__main__":
    main()
