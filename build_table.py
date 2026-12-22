"""Combine NPCI's monthly top-50 remitter bank files into data/upi_banks_clean.csv.

The month comes from the file name. Only the first 8 columns hold the table.
"""
import re
from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent / "data"
COLS = ["rank", "bank_raw", "volume_mn", "approved_pct", "bd_pct", "td_pct",
        "reversals_mn", "reversal_success_pct"]

def num(s):
    return pd.to_numeric(s.astype(str).str.replace(r"[,%\s]", "", regex=True), errors="coerce")

frames = []
for f in sorted((DATA / "raw").glob("*.xlsx")):
    y, m = re.search(r"-(\d{4})-([A-Z][a-z]{2})-Remitter", f.name).groups()
    d = pd.read_excel(f, header=None, dtype=str).iloc[:, :8]
    title, header = d.iloc[0, 0], d.iloc[1, 1]
    d.columns = COLS
    d = d[num(d["rank"]).notna()].copy()
    for c in COLS:
        if c != "bank_raw":
            d[c] = num(d[c])
    d.insert(0, "month", pd.to_datetime(f"{y}-{m}-01", format="%Y-%b-%d"))
    if f"{m}'{y[2:]}" not in title:
        print(f"title mismatch: file {m} {y} | title: {title} | header: {header}")
    frames.append(d)

df = pd.concat(frames, ignore_index=True)
# Same bank, different spellings across months
df["bank"] = (df["bank_raw"].str.upper().str.replace(r"[.,]", "", regex=True)
              .str.replace(r"\b(LTD|LIMITED)\b", "", regex=True)
              .str.replace(r"\s+", " ", regex=True).str.strip())
# Renamed bank: NPCI's own label links the two names
df["bank"] = df["bank"].replace({
    "NORTH EAST SMALL FINANCE BANK": "SLICE SMALL FINANCE BANK",
    "SLICE SMALL FINANCE BANK (NORTH EAST SMALL FINANCE BANK )": "SLICE SMALL FINANCE BANK"})
df.to_csv(DATA / "upi_banks_clean.csv", index=False)

if __name__ == "__main__":
    have = set(df["month"])
    want = pd.date_range("2025-11-01", "2026-11-01", freq="MS")
    print("missing months:", [d.strftime("%b %Y") for d in want if d not in have])
    print("rows per month ok:", (df.groupby("month").size() == 50).all(), "| rows", len(df))
    print("duplicate bank-months:", df.duplicated(["month", "bank"]).sum())
    off = (df[["approved_pct", "bd_pct", "td_pct"]].sum(axis=1) - 100).abs() > 0.1
    print("rows not adding to 100%:\n", df[off][["month", "bank", "approved_pct", "bd_pct", "td_pct"]])
    print("blanks:\n", df[df.isna().any(axis=1)][["month", "bank", "reversals_mn", "reversal_success_pct"]])
    print("bank names:", df["bank"].nunique()); print(sorted(df["bank"].unique()))
    a, b = (df[df.month == x].set_index("bank")["volume_mn"] for x in ("2026-07-01", "2026-08-01"))
    print("Jul vs Aug identical volumes:", int((a.reindex(b.index) == b).sum()), "of 50")
