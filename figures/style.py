"""Shared look of the figures."""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

BLUE = "#257de0"
ORANGE = "#f47230"
INK = "#191919"
MUTED = "#666666"
GRID = "#e6e6e6"

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 10,
        "axes.edgecolor": MUTED,
        "axes.labelcolor": INK,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "xtick.color": MUTED,
        "ytick.color": MUTED,
        "text.color": INK,
        "savefig.dpi": 200,
        "savefig.facecolor": "white",
    }
)


def heading(fig, title, subtitle, x=0.02, top=0.965, gap=0.065):
    """Bold title and a grey line under it, both from the left edge."""
    fig.text(x, top, title, fontsize=14, fontweight="bold", va="top")
    fig.text(x, top - gap, subtitle, fontsize=10, color=MUTED, va="top", linespacing=1.4)
