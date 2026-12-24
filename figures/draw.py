#!/usr/bin/env python3
"""Draw every figure that comes from the tables:   python figures/draw.py

The picture of the two lungs needs two scans. It has its own script, two_lungs.py.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE)]
from exams import cancer, covid, heartbeat, trap  # noqa: E402
from style import BLUE, GRID, INK, MUTED, ORANGE, heading, plt  # noqa: E402

TABLES = HERE.parent / "tables"


def exam_results():
    table, outcome = covid.france("locked")
    rows = [("France, Covid", covid.main_exam(table, outcome), "needed a breathing machine or died")]
    table, outcome = covid.new_york()
    rows.append(("New York, Covid", covid.main_exam(table, outcome), "needed a breathing machine or died"))
    found = cancer.every_exam()
    rows.append(("Netherlands, lung cancer", found["Netherlands"], "died"))
    rows.append(("US, lung cancer, surgery", found["US, surgery"], "died"))
    rows.append(("US, lung cancer, radiation", found["US, radiation"], "died"))
    rows.append(("US, mixed cancers", found["US, mixed cancers"], "died"))
    return rows


def exams(out):
    """One step more patchiness, and how much the risk goes up, in six groups."""
    rows = exam_results()
    fig = plt.figure(figsize=(9, 4.9))
    heading(
        fig,
        "The same number pointed the same way in six groups of patients",
        "How many times higher the odds (Covid) or the death rate (cancer) for one step (1 SD) more patchiness,\n"
        "with a 95% range. Age, sex, lung size and visible disease are held equal. In cancer the stage is too.",
        gap=0.07,
    )
    ax = fig.add_axes([0.40, 0.13, 0.57, 0.63])
    ax.axvline(1, color=INK, lw=1)
    for y, (name, r, what) in zip(range(len(rows))[::-1], rows):
        colour = ORANGE if "Covid" in name else BLUE
        ax.plot([r["low"], r["high"]], [y, y], color=colour, lw=2.5, solid_capstyle="round")
        ax.plot(r["ratio"], y, "o", color=colour, ms=9)
        ax.text(-0.02, y + 0.16, name, transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=11)
        text = f"{r['events']} of {r['people']} {what}"
        ax.text(-0.02, y - 0.20, text, transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=9, color=MUTED)
        ax.text(r["ratio"], y + 0.24, f"{r['ratio']:.2f}", ha="center", va="bottom", fontsize=10)
    ax.set_xscale("log")
    ax.set_xticks([1, 1.5, 2, 3, 4], ["no change", "1.5 times", "2 times", "3 times", "4 times"])
    ax.minorticks_off()
    ax.set_xlim(0.92, 5.1)
    ax.set_ylim(-0.6, len(rows) - 0.35)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.grid(axis="x", color=GRID)
    ax.set_axisbelow(True)
    fig.savefig(out)
    return fig


def wilson(bad, people):
    """95% range of a share."""
    z = 1.96
    share = bad / people
    middle = (share + z**2 / (2 * people)) / (1 + z**2 / people)
    half = z / (1 + z**2 / people) * np.sqrt(share * (1 - share) / people + z**2 / (4 * people**2))
    return middle - half, middle + half


def quarter_counts():
    out = {}
    for name, (table, outcome) in {
        "France\nCovid": covid.france("locked"),
        "New York\nCovid": covid.new_york(),
    }.items():
        out[name] = covid.by_quarter(table, outcome)
    names = {
        "Netherlands": "Netherlands\nlung cancer",
        "US, surgery": "US, surgery\nlung cancer",
        "US, radiation": "US, radiation\nlung cancer",
        "US, mixed cancers": "US\nmixed cancers",
    }
    counts = cancer.by_quarter()
    out.update({label: counts[name] for name, label in names.items()})
    return out


def quarters(out):
    """Raw share of bad outcomes in each quarter. Nothing is held equal here."""
    counts = quarter_counts()
    fig = plt.figure(figsize=(9, 3.9))
    heading(
        fig,
        "The raw counts, before anything is held equal",
        "Share of people with a bad outcome, from the most even quarter (left) to the patchiest (right), with a 95% range.\n"
        "Covid: breathing machine or death. Cancer: death during the years of follow up.",
        gap=0.085,
    )
    for n, (name, parts) in enumerate(counts.items()):
        ax = fig.add_axes([0.062 + n * 0.157, 0.10, 0.137, 0.50])
        colour = ORANGE if "Covid" in name else BLUE
        share = [100 * bad / people for people, bad in parts]
        ranges = np.array([wilson(bad, people) for people, bad in parts]) * 100
        for q in range(4):
            ax.plot([q, q], ranges[q], color=colour, lw=2, alpha=0.45, solid_capstyle="round")
            ax.plot(q, share[q], "o", color=colour, ms=8, alpha=1)
        ax.plot(range(4), share, color=colour, lw=1, alpha=0.5)
        ax.set_title(name, fontsize=10, loc="left", linespacing=1.3)
        ax.set_xlim(-0.5, 3.5)
        ax.set_ylim(0, 102)
        ax.set_xticks([0, 3], ["even", "patchy"], fontsize=9)
        ax.set_yticks([0, 25, 50, 75, 100], ["0", "25", "50", "75", "100%"] if n == 0 else [""] * 5, fontsize=9)
        ax.tick_params(length=0)
        ax.grid(axis="y", color=GRID)
        ax.set_axisbelow(True)
        ax.spines["left"].set_visible(False)
    fig.savefig(out)
    return fig


def breath(out):
    """What the heart says about the breath, against what the lungs show."""
    t = pd.read_csv(TABLES / "breath_exam.csv")
    real, reading = (np.log1p(t[c] / 100) for c in ("real_change_percent", "heart_reading_percent"))
    explained = 100 * (1 - np.var(real - reading) / np.var(real))
    big = real.abs() > 0.10
    right = 100 * (np.sign(real) == np.sign(reading))[big].mean()
    before, after = 100 * real.std(), 100 * (real - reading).std()
    low, high = -50, 65
    outside = int(((t.real_change_percent > high) | (t.heart_reading_percent > high)).sum())
    fig = plt.figure(figsize=(9, 5.2))
    heading(
        fig,
        "The heart knows how deep the breath was",
        f"Change in lung size over two years. Each dot is one of {len(t):,} people the reader had never seen.\n"
        f"The heart explains {explained:.0f}% of the change. The reader never sees the lungs.",
        gap=0.068,
    )
    ax = fig.add_axes([0.095, 0.115, 0.55, 0.66])
    ax.plot([low, high], [low, high], color=INK, lw=1, zorder=1)
    ax.scatter(t.heart_reading_percent, t.real_change_percent, s=9, color=BLUE, alpha=0.35, lw=0, zorder=2)
    ax.set_xlim(low, high)
    ax.set_ylim(low, high)
    ticks = [-40, -20, 0, 20, 40, 60]
    names = [f"{v:+d}%".replace("-", "\u2212") if v else "0" for v in ticks]
    ax.set_xticks(ticks, names)
    ax.set_yticks(ticks, names)
    ax.set_xlabel("What the heart says")
    ax.set_ylabel("What the lungs show")
    ax.grid(color=GRID)
    ax.set_axisbelow(True)
    notes = [
        (0.72, f"{right:.0f}%", "right about the direction,\nwhen the lungs changed\nby more than 10%"),
        (0.50, f"{before:.1f}% to {after:.1f}%", "the usual change, before and\nafter taking out what the\nheart says"),
        (0.28, "no link", "when I use the heart of\nsomebody else"),
    ]
    for y, big, small in notes:
        fig.text(0.69, y, big, fontsize=15, fontweight="bold", color=BLUE, va="top")
        fig.text(0.69, y - 0.062, small, fontsize=10, color=INK, va="top", linespacing=1.4)
    fig.text(0.69, 0.10, f"{outside} people fall outside the frame.", fontsize=9, color=MUTED, va="top")
    fig.savefig(out)
    return fig


def pulse(out):
    """Brightness change of the lung and of the controls for 1 mm of heart."""
    found = heartbeat.all_tissues()
    names = {
        "right_lung": "Right lung", "left_lung": "Left lung",
        "muscle": "Muscle", "fat": "Fat", "air": "Air around the body",
    }
    # From the locked run. This control needs the slices, not only the table.
    wrong_heart = {
        "Right lung, wrong heart": (0.0206, 0.0058, 0.0357),
        "Left lung, wrong heart": (0.0097, -0.0059, 0.0253),
    }
    rows = [(names[k], (r["gain"], r["low"], r["high"])) for k, r in found.items()]
    rows = rows[:2] + list(wrong_heart.items()) + rows[2:]
    fig = plt.figure(figsize=(9, 4.0))
    heading(
        fig,
        "When the heart swells, the lung gets a little darker",
        "Change in brightness for every mm the heart gets wider, in 4,982 people, with a 95% range.\n"
        "With the heart of another person the link is gone. Muscle, fat and air hardly move.",
        gap=0.085,
    )
    ax = fig.add_axes([0.255, 0.15, 0.715, 0.55])
    ax.axvline(0, color=INK, lw=1)
    for y, (name, (value, low, high)) in zip(range(len(rows))[::-1], rows):
        lung = name in ("Right lung", "Left lung")
        colour = BLUE if lung else MUTED
        ax.plot([low, high], [y, y], color=colour, lw=3, solid_capstyle="round")
        ax.plot(value, y, "o", color=colour, ms=8)
        ax.text(-0.015, y, name, transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=10.5)
        if lung:
            ax.text(value, y + 0.32, f"{value:.2f} HU".replace("-", "\u2212"), ha="center", va="bottom", fontsize=9.5)
    ax.set_xlim(-0.65, 0.15)
    ax.set_ylim(-0.6, len(rows) - 0.1)
    ax.set_xticks([-0.6, -0.4, -0.2, 0], ["\u22120.6", "\u22120.4", "\u22120.2", "0"])
    ax.set_xlabel("HU per mm (negative is darker)")
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.grid(axis="x", color=GRID)
    ax.set_axisbelow(True)
    fig.savefig(out)
    return fig


def trap_figure(out):
    """The same rule, counted from the first scan and from the second."""
    found = trap.results()
    rows = [
        ("Change counted from the first scan", found["from_first_scan"], ORANGE),
        ("Same rule, same people,\nchange counted from the second scan", found["from_second_scan"], MUTED),
    ]
    fig = plt.figure(figsize=(9, 3.1))
    heading(
        fig,
        "The first scan seems to know the future. It does not.",
        f"How often a one line rule names the lung that will shrink more ({rows[0][1]['people']:,} people, the fifth that changed most).\n"
        "The rule: the lung that looks relatively big today will shrink more.",
        top=0.95,
        gap=0.115,
    )
    ax = fig.add_axes([0.36, 0.19, 0.60, 0.42])
    ax.axvline(50, color=INK, lw=1)
    for y, (name, r, colour) in zip((1, 0), rows):
        value, low, high = (100 * r[k] for k in ("value", "low", "high"))
        ax.plot([low, high], [y, y], color=colour, lw=3, solid_capstyle="round")
        ax.plot(value, y, "o", color=colour, ms=10)
        ax.text(high + 0.6, y, f"{value:.0f}% right", va="center", fontsize=11, fontweight="bold", color=INK)
        ax.text(-0.02, y, name, transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=10.5, linespacing=1.3)
    ax.set_xlim(44, 72)
    ax.set_ylim(-0.6, 1.6)
    ax.set_xticks([50, 60, 70], ["50%\na coin toss", "60%", "70%"])
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.grid(axis="x", color=GRID)
    ax.set_axisbelow(True)
    fig.savefig(out)
    return fig


FIGURES = {
    "exams.png": exams,
    "quarters.png": quarters,
    "breath.png": breath,
    "heartbeat.png": pulse,
    "trap.png": trap_figure,
}

if __name__ == "__main__":
    for name, function in FIGURES.items():
        plt.close(function(HERE / name))
        print("figures/" + name)
