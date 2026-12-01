"""Closures kept rising a year into the pandemic.

Dumbbell chart of the share of fish and shrimp value chain actors in Bangladesh
that had closed, by segment, in survey Round 1 (Mar-Apr 2021) and Round 2
(Jun-Jul 2021). Data: Table 1 of Kabir, Bin Khaled, Narayanan & Rashid (2023),
transcribed in data/table1_outcomes.csv.

Writes figures/closures_by_segment_{light,dark}.png (transparent backgrounds,
colours matching razinkabir.com's light and dark themes).
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib import font_manager
from matplotlib.lines import Line2D

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "table1_outcomes.csv"
OUT = ROOT / "figures"

# Bundled Public Sans (SIL OFL) so the chart renders the same everywhere
for ttf in sorted((ROOT / "fonts").glob("*.ttf")):
    font_manager.fontManager.addfont(str(ttf))
plt.rcParams.update({"font.family": "Public Sans", "font.size": 10})

# razinkabir.com palette
THEMES = {
    "light": {"ink": "#15302E", "soft": "#4A5E5B", "accent": "#2F6B7E", "grid": "#CFD9D5", "page": "#F2F5F3"},
    "dark":  {"ink": "#E4ECE8", "soft": "#9DB1AC", "accent": "#86BCCB", "grid": "#233936", "page": "#0E1D1C"},
}
CHAINS = ["Fish", "Shrimp"]
SEGMENTS = {"Fish": ["Farmers", "Traders", "Hatcheries", "Feed millers"],
            "Shrimp": ["Farmers", "Traders", "Hatcheries", "Processors", "Exporters"]}
SMALL_N = 30   # groups this small move a lot with one or two respondents


def load() -> pd.DataFrame:
    df = pd.read_csv(DATA)
    assert len(df) == 18 and set(df["round"]) == {1, 2}, "expected 9 segments x 2 rounds"
    pct = [c for c in df.columns if c.endswith("_pct")]
    assert df[pct].apply(lambda s: s.between(0, 100)).all().all(), "percentages out of range"
    wide = df.pivot_table(index=["chain", "segment"], columns="round",
                          values=["closure_pct", "n"]).reset_index()
    wide.columns = ["chain", "segment", "r1", "r2", "n1", "n2"]
    return wide


def draw(wide: pd.DataFrame, theme: str) -> None:
    c = THEMES[theme]
    fig, ax = plt.subplots(figsize=(7.6, 6.0), dpi=200)
    fig.patch.set_alpha(0)
    ax.set_facecolor("none")

    # Row positions, top to bottom, with a gap and a header row per chain
    rows, headers, y = [], [], 0.0
    for chain in CHAINS:
        headers.append((chain, y)); y -= 1.0
        for seg in SEGMENTS[chain]:
            rec = wide[(wide.chain == chain) & (wide.segment == seg)].iloc[0]
            rows.append((rec, y)); y -= 1.0
        y -= 0.5

    xmax = 55
    for x in range(0, 51, 10):
        ax.axvline(x, color=c["grid"], lw=0.8, zorder=0)
    for rec, y in rows:
        ax.plot([rec.r1, rec.r2], [y, y], color=c["soft"], lw=2.2, alpha=0.45,
                solid_capstyle="round", zorder=1)
        # ring filled with the page colour so the connecting line doesn't show through
        ax.scatter(rec.r1, y, s=70, facecolor=c["page"], edgecolor=c["soft"], linewidth=1.6, zorder=2)
        ax.scatter(rec.r2, y, s=95, color=c["accent"], edgecolor=c["page"], linewidth=1.6, zorder=3)
        ax.text(rec.r1 - 1.4, y, f"{rec.r1:.0f}", ha="right", va="center", fontsize=9.5, color=c["soft"])
        ax.text(rec.r2 + 1.4, y, f"{rec.r2:.0f}%", ha="left", va="center", fontsize=10,
                color=c["ink"], fontweight="semibold")
        small = rec.n2 < SMALL_N
        ax.text(-2.5, y, rec.segment, ha="right", va="center", fontsize=10.5, color=c["ink"])
        ax.text(xmax + 9, y, f"{rec.n1:.0f} / {rec.n2:.0f}{'*' if small else ''}", ha="right",
                va="center", fontsize=9.5, color=c["soft"])
    for chain, y in headers:
        ax.text(-2.5, y, f"{chain} value chain", ha="right", va="center", fontsize=10.5,
                color=c["ink"], fontweight="semibold")
    ax.text(xmax + 9, headers[0][1], "Respondents R1 / R2", ha="right", va="center", fontsize=9.5, color=c["soft"])

    ax.set_xlim(0, xmax + 9)
    ax.set_ylim(rows[-1][1] - 0.8, headers[0][1] + 0.6)
    ax.set_xticks(range(0, 51, 10))
    ax.set_xticklabels([f"{x}%" for x in range(0, 51, 10)])
    ax.tick_params(axis="x", colors=c["soft"], labelsize=9.5, length=0, pad=6)
    ax.set_yticks([])
    for side in ax.spines.values():
        side.set_visible(False)
    ax.set_xlabel("Share of surveyed actors closed at the time of the survey", color=c["soft"],
                  fontsize=9.5, labelpad=8)

    fig.text(0.03, 0.965, "Closures kept rising a year into the pandemic", fontsize=15.5,
             fontweight="semibold", color=c["ink"], va="top")
    fig.text(0.03, 0.912, "Fish and shrimp value chain actors in Bangladesh that had closed, by segment",
             fontsize=10.5, color=c["soft"], va="top")
    legend = [Line2D([], [], ls="none", marker="o", ms=7, mfc=c["page"], mec=c["soft"], mew=1.6,
                     label="Round 1 (Mar–Apr 2021)"),
              Line2D([], [], ls="none", marker="o", ms=8, mfc=c["accent"], mec=c["page"], mew=1.2,
                     label="Round 2 (Jun–Jul 2021)")]
    leg = fig.legend(handles=legend, loc="upper left", bbox_to_anchor=(0.025, 0.88), ncol=2,
                     frameon=False, fontsize=10, handletextpad=0.4, columnspacing=1.6)
    for t in leg.get_texts():
        t.set_color(c["ink"])
    fig.text(0.03, 0.02,
             f"* Fewer than {SMALL_N} respondents in Round 2; a single respondent shifts the share by 3–8 points.\n"
             "Source: Kabir, Bin Khaled, Narayanan & Rashid (2023), Applied Economic Perspectives and Policy, "
             "Table 1.",
             fontsize=8.5, color=c["soft"], va="bottom", linespacing=1.5)

    fig.subplots_adjust(left=0.21, right=0.97, top=0.79, bottom=0.2)
    OUT.mkdir(exist_ok=True)
    path = OUT / f"closures_by_segment_{theme}.png"
    fig.savefig(path, transparent=True, metadata={"Software": None})
    plt.close(fig)
    print(f"Wrote {path.relative_to(ROOT)}")


if __name__ == "__main__":
    data = load()
    for name in THEMES:
        draw(data, name)
