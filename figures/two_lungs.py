#!/usr/bin/env python3
"""Draw the picture at the top of the README: two lungs that look the same.

    python figures/two_lungs.py FOLDER_OF_R01-123 FOLDER_OF_R01-095

Both scans are public (NSCLC Radiogenomics). DATA_SOURCES.md says where to get
them. The pair was picked by a rule that never looks at who died: same hospital,
same scanner maker, same slices, same sex, lungs of the same size and density.
Among those pairs it is the one with the largest gap in patchiness.
"""
import sys
from pathlib import Path

import numpy as np
from matplotlib.colors import LinearSegmentedColormap
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE)]
from patchiness import find_lungs, patchiness, to_grid  # noqa: E402
from patchiness.grid import BOX_MM, STEP_MM  # noqa: E402
from patchiness.read_scan import read_scan  # noqa: E402
from patchiness.score import healthy_tissue, leftover  # noqa: E402
from style import BLUE, INK, MUTED, ORANGE, heading, plt  # noqa: E402

LIMIT = 45  # HU
PATCHES = LinearSegmentedColormap.from_list(
    "patches", ["#0b3f86", BLUE, "#a9cdf5", "#f7f7f7", "#fbc7a8", ORANGE, "#a23608"]
)


def slice_through(folder, share):
    """One coronal slice of the scan, and the leftover density on the same slice."""
    volume, _ = read_scan(folder)
    found = find_lungs(volume)
    grid = to_grid(found)
    tissue = healthy_tissue(grid)
    left = np.zeros(tissue.shape, np.float32)
    left[tissue] = leftover(grid, tissue) * 1000

    # Carry the 4 mm grid back to the 2 mm scan.
    lung = found["lung"]
    slices = np.where(lung.sum((1, 2)) > 100)[0]
    _, rows, columns = np.where(lung)
    start = np.array([slices[0], np.percentile(rows, 1), np.percentile(columns, 1)]) * 2
    offset = start - grid["scale"] * BOX_MM[:, 0]
    y = int(np.percentile(rows, 1) + share * (np.percentile(rows, 99) - np.percentile(rows, 1)))
    z, x = np.indices(lung[:, y].shape)
    place = [(axis * 2 - o) / (s * STEP_MM) for axis, o, s in zip((z, np.full_like(z, y), x), offset, grid["scale"])]
    colour = ndi.map_coordinates(left, place, order=0)
    shown = ndi.map_coordinates(tissue.astype(np.uint8), place, order=0) > 0

    # Put both on one picture frame of the same size, with the lungs in the middle.
    corner = found["corner"]
    whole = found["volume"][:, y + corner[1]]
    full = np.full(whole.shape, np.nan, np.float32)
    full[corner[0] : corner[0] + lung.shape[0], corner[2] : corner[2] + lung.shape[2]] = np.where(shown, colour, np.nan)
    return on_frame(whole, corner, lung.shape, -1000), on_frame(full, corner, lung.shape, np.nan), patchiness(grid)["patchiness"]


def on_frame(image, corner, shape, empty, frame=(146, 168)):
    out = np.full(frame, empty, np.float32)
    first = [corner[a] + shape[a] // 2 - frame[n] // 2 for n, a in enumerate((0, 2))]
    take = [slice(max(f, 0), min(f + size, image.shape[n])) for n, (f, size) in enumerate(zip(first, frame))]
    put = tuple(slice(t.start - f, t.stop - f) for t, f in zip(take, first))
    out[put] = image[tuple(take)]
    return out


def draw(folders, out, share=0.56):
    fig = plt.figure(figsize=(10, 4.15))
    heading(
        fig,
        "To the eye these lungs look alike. One pair is even, the other is patchy.",
        "Two men with lung cancer, 69 and 74. Same scanner model, lungs of 6.2 and 6.3 litres, same average density.\n"
        "The colours show the healthy looking part only, after I took out what the position and the vessels explain.",
        gap=0.085,
    )
    scans = [slice_through(folder, share) for folder in folders]
    wide, high, low = 0.234, 0.234 * 10 / 4.15 * 146 / 168, 0.155
    for n, (scan, patches, score) in enumerate(scans):
        west = 0.02 + n * (2 * wide + 0.024)
        a = fig.add_axes([west, low, wide, high])
        b = fig.add_axes([west + wide + 0.004, low, wide, high])
        for ax in (a, b):
            ax.imshow(scan, cmap="gray", vmin=-1000, vmax=300, origin="lower", aspect="auto", interpolation="bilinear")
            ax.set_axis_off()
        b.imshow(np.zeros_like(scan), cmap="gray", vmin=0, vmax=1, alpha=0.45, origin="lower", aspect="auto")
        image = b.imshow(patches, cmap=PATCHES, vmin=-LIMIT, vmax=LIMIT, origin="lower", aspect="auto", interpolation="nearest")
        over = low + high + 0.012
        fig.text(west, over, "The scan", fontsize=10, color=MUTED)
        fig.text(west + wide + 0.004, over, "What is left", fontsize=10, color=MUTED)
        name, colour = (("Even", BLUE), ("Patchy", "#c4500f"))[n]
        fig.text(west, low - 0.035, name, fontsize=11, fontweight="bold", color=colour, va="top")
        fig.text(west + (0.05, 0.066)[n], low - 0.035, f"patchiness {score * 1000:.0f} HU", fontsize=11, color=INK, va="top")
    bar = fig.add_axes([0.805, low - 0.062, 0.125, 0.022])
    fig.colorbar(image, cax=bar, orientation="horizontal", ticks=[-40, 0, 40])
    bar.set_xticklabels(["\u221240", "0", "+40 HU"])
    bar.tick_params(labelsize=9, length=2, pad=2)
    fig.text(0.799, low - 0.051, "lighter", fontsize=10, color=INK, ha="right", va="center")
    fig.text(0.936, low - 0.051, "denser", fontsize=10, color=INK, ha="left", va="center")
    fig.savefig(out)
    return fig


if __name__ == "__main__":
    plt.close(draw(sys.argv[1:3], HERE / "two_lungs.png"))
