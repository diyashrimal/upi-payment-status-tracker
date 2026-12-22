"""Draw the 3 case-study charts and save the small summary tables behind them."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).parent
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)
BOX = dict(facecolor="white", edgecolor="none", pad=1.5)
BLUE, ORANGE, INK, MUTED, GRID = "#257de0", "#f47230", "#191919", "#666666", "#e4e4e4"
plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["Helvetica Neue", "Arial", "DejaVu Sans"],
                     "font.size": 11, "text.color": INK, "axes.edgecolor": GRID,
                     "xtick.color": MUTED, "ytick.color": MUTED, "figure.dpi": 160})

df = pd.read_csv(ROOT / "data" / "upi_banks_clean.csv", parse_dates=["month"])
df["bd_mn"] = df.volume_mn * df.bd_pct / 100
df["td_mn"] = df.volume_mn * df.td_pct / 100
m = df.groupby("month")[["volume_mn", "bd_mn", "td_mn", "reversals_mn"]].sum()
m["bd_pct"] = 100 * m.bd_mn / m.volume_mn
m["td_pct"] = 100 * m.td_mn / m.volume_mn
m["reversals_per_1000"] = 1000 * m.reversals_mn / m.volume_mn

# Nov 2022 and Nov 2023 have no downloadable file. These are the same top-50
# totals, worked out from the tables shown on NPCI's page (read 22 Dec 2026).
early = pd.DataFrame({"volume_mn": [7719.5, 11561.7], "bd_pct": [6.23, 4.77], "td_pct": [1.018, 0.687],
                      "reversals_mn": [38.86, 44.43]}, index=pd.to_datetime(["2022-11-01", "2023-11-01"]))
early["reversals_per_1000"] = 1000 * early.reversals_mn / early.volume_mn
cols = ["volume_mn", "bd_pct", "td_pct", "reversals_mn", "reversals_per_1000"]
novs = pd.concat([early[cols], m.loc[m.index.month == 11, cols]])
latest = m.index.max()
recent = m.loc[latest - pd.DateOffset(months=12):, cols]  # latest month plus the 12 before it
novs.round(3).to_csv(OUT / "01_november_by_year.csv", index_label="month")
recent.round(3).to_csv(OUT / "02_monthly_trend.csv", index_label="month")

start12 = latest - pd.DateOffset(months=11)
last12 = df[df.month >= start12]
if last12.month.nunique() != 12:
    raise SystemExit("A month is missing from the latest 12. Add its file to data/raw first.")
b = last12.groupby("bank").agg(months=("month", "nunique"), volume_mn=("volume_mn", "sum"),
                               reversals_mn=("reversals_mn", "sum"))
b = b[b.months == 12].nlargest(10, "volume_mn")
b["reversals_per_1000"] = 1000 * b.reversals_mn / b.volume_mn
b = b.sort_values("reversals_per_1000", ascending=False)
b.round(3).to_csv(OUT / "03_bank_comparison.csv")
avg = 1000 * last12.reversals_mn.sum() / last12.volume_mn.sum()

def frame(title, sub, note, size=(8.4, 4.9), left=0.08):
    fig, ax = plt.subplots(figsize=size)
    fig.subplots_adjust(left=left, right=0.95, top=0.80, bottom=0.16)
    fig.text(0.03, 0.935, title, size=14.5, weight="bold")
    fig.text(0.03, 0.875, sub, size=10.5, color=MUTED)
    fig.text(0.03, 0.03, note, size=8.5, color=MUTED)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.tick_params(length=0); ax.set_axisbelow(True)
    return fig, ax

SRC = "Source: NPCI monthly statistics, top 50 payer banks by volume."

# 1. Long-term change
fig, ax = frame("Business declines are rising while technical declines fall",
                "Share of payments declined, November of each year (%)",
                SRC + " Totals weighted by payment volume.")
x = range(len(novs))
for col, c, name in [("bd_pct", BLUE, "Business declines"), ("td_pct", ORANGE, "Technical declines")]:
    ax.plot(x, novs[col], color=c, lw=2, solid_capstyle="round", marker="o", ms=8, mec="white", mew=1.6, label=name)
    for i in (0, len(novs) - 1):
        ax.annotate(f"{novs[col].iloc[i]:.1f}%", (i, novs[col].iloc[i]), xytext=(0, 10),
                    textcoords="offset points", ha="center", weight="bold", bbox=BOX, zorder=5)
ax.set_xticks(list(x), [d.strftime("%b %Y") for d in novs.index])
ax.set_ylim(0, 14); ax.set_yticks(range(0, 15, 2)); ax.grid(axis="y", color=GRID, lw=0.8)
ax.legend(frameon=False, loc="upper left", ncol=2)
fig.savefig(OUT / "01_declines_by_year.png"); plt.close(fig)

# 2. Monthly reversals
lo, hi = recent.reversals_mn.min(), recent.reversals_mn.max()
fig, ax = frame(f"UPI sees {lo:.0f} to {hi:.0f} million debit reversals a month",
                "Debit reversals per month (millions)", SRC + " A debit reversal is meant to return money when a payment fails.")
bars = ax.bar(range(len(recent)), recent.reversals_mn, width=0.5, color=BLUE)
for i, v in enumerate(recent.reversals_mn):
    if v in (lo, hi) or i == len(recent) - 1:
        ax.annotate(f"{v:.0f}", (i, v), xytext=(0, 4), textcoords="offset points", ha="center", weight="bold", bbox=BOX, zorder=5)
ax.set_xticks(range(len(recent)), [d.strftime("%b") + (f"\n{d.year}" if i == 0 or d.month == 1 else "")
                                   for i, d in enumerate(recent.index)])
ax.set_ylim(0, 120); ax.set_yticks(range(0, 121, 20)); ax.grid(axis="y", color=GRID, lw=0.8)
fig.savefig(OUT / "02_reversals_by_month.png"); plt.close(fig)

# 3. Bank comparison
names = [n.title().replace("Hdfc", "HDFC").replace(" Of ", " of ") for n in b.index]
fig, ax = frame(f"Debit reversal rates differ about {b.reversals_per_1000.max() / b.reversals_per_1000.min():.0f}x between large banks",
                f"Debit reversals per 1,000 payments, 10 largest payer banks, {start12:%b %Y} to {latest:%b %Y}",
                SRC + " Rate only; it does not show whether customers lost money.", left=0.27)
ax.barh(range(len(b)), b.reversals_per_1000, height=0.5, color=BLUE)
for i, v in enumerate(b.reversals_per_1000):
    ax.annotate(f"{v:.1f}", (v, i), xytext=(5, 0), textcoords="offset points", va="center", weight="bold", bbox=BOX, zorder=5)
ax.axvline(avg, color=MUTED, lw=1.5, ls=(0, (6, 4)))
ax.annotate(f"Top-50 average {avg:.1f}", (avg, len(b) - 0.45), xytext=(6, 0), textcoords="offset points", color=MUTED, size=9.5, va="center")
ax.set_yticks(range(len(b)), names); ax.tick_params(axis="y", labelcolor=INK); ax.set_ylim(len(b) - 0.2, -0.6)
ax.set_xticks([]); ax.spines["bottom"].set_visible(False)
fig.savefig(OUT / "03_reversals_by_bank.png"); plt.close(fig)

print(novs.round(2).to_string()); print(b.round(2).to_string()); print("top-50 average", round(avg, 2))
print("12-month reversals (mn)", round(last12.reversals_mn.sum(), 1), "| volume (mn)", round(last12.volume_mn.sum(), 0))
