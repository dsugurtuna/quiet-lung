"""The heartbeat in the lung: does the lung get darker when the heart swells?

A slow CT scanner takes each slice at another moment. So the heart grows and
shrinks from slice to slice, and the lung follows. For every person the table
holds two sums over the slices, near that person's own pulse:

    xy   heart width change (mm) times brightness change (HU)
    xx   heart width change (mm) squared

The sum of all xy over the sum of all xx is the gain: how many HU the tissue
changes when the heart gets 1 mm wider. Muscle, fat and air are the controls.
"""
from pathlib import Path

import numpy as np
import pandas as pd

TABLE = Path(__file__).parent.parent / "tables" / "heartbeat.csv"
TISSUES = ("right_lung", "left_lung", "muscle", "fat", "air")


def gain(xy, xx, repeats=5000, seed=20261225):
    """Pooled gain, and a 95% range from drawing the people again and again."""
    known = np.isfinite(xy) & np.isfinite(xx)
    xy, xx = np.asarray(xy)[known], np.asarray(xx)[known]
    rng = np.random.default_rng(seed)
    draws = [rng.multinomial(len(xy), np.full(len(xy), 1 / len(xy)), 250) for _ in range(repeats // 250)]
    pooled = np.concatenate([(w @ xy) / (w @ xx) for w in draws])
    low, high = np.percentile(pooled, [2.5, 97.5])
    return dict(gain=float(xy.sum() / xx.sum()), low=float(low), high=float(high), people=int(len(xy)))


def all_tissues():
    t = pd.read_csv(TABLE)
    return {name: gain(t[f"{name}_xy"], t[f"{name}_xx"]) for name in TISSUES}
