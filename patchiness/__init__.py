"""Patchiness: how uneven the healthy looking part of a lung is on one CT scan."""
from .grid import to_grid
from .lungs import find_lungs
from .score import patchiness, quarter, simple_measures

__all__ = ["find_lungs", "measure", "patchiness", "quarter", "simple_measures", "to_grid"]


def measure(volume):
    """Score a 2 mm chest CT volume (HU, head up, back at the end of y, left at the end of x)."""
    grid = to_grid(find_lungs(volume))
    return {**patchiness(grid), **simple_measures(grid)}
