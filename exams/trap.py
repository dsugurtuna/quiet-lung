"""The trap: a first scan that seems to know the future.

Take a one line rule. "The lung that looks relatively big today will shrink
more." Count the change from the first scan and the rule looks clever. Count it
from the second scan and the rule is a coin toss. Nothing about the person
changed between the two counts. Only the starting point did.
"""
from pathlib import Path

import numpy as np
import pandas as pd

TABLE = Path(__file__).parent.parent / "tables" / "breath_scans.csv.gz"


def side_balance():
    """Log of right over left lung size, for people with a scan in all three years."""
    t = pd.read_csv(TABLE, usecols=["person", "year", "right_ml", "left_ml"])
    t["balance"] = np.log(t.right_ml / t.left_ml)
    return t.pivot(index="person", columns="year", values="balance")[[0, 1, 2]].dropna().to_numpy()


def right_side(first, change, top=0.2):
    """How often the rule names the lung that lost more, in the fifth that changed most."""
    guess = -np.sign(first - np.median(first))
    change = change - np.median(change)
    size = np.abs(change)
    most = size >= np.quantile(size, 1 - top)
    return float(np.mean(guess[most] == np.sign(change[most])))


def real_share(b):
    """Share of the two year change that is real. The rest is noise of single scans."""
    noise = np.var(b[:, 0] - 2 * b[:, 1] + b[:, 2]) / 3
    return float(1 - noise / np.var(b[:, 2] - b[:, 0]))


def spread(b, function, repeats=2000, seed=18):
    rng = np.random.default_rng(seed)
    draws = [function(b[rng.integers(0, len(b), len(b))]) for _ in range(repeats)]
    return [float(v) for v in np.percentile(draws, [2.5, 97.5])]


def results():
    b = side_balance()
    questions = dict(
        from_first_scan=lambda b: right_side(b[:, 0], b[:, 2] - b[:, 0]),
        from_second_scan=lambda b: right_side(b[:, 0], b[:, 2] - b[:, 1]),
        real_share=real_share,
    )
    out = {}
    for name, function in questions.items():
        low, high = spread(b, function)
        out[name] = dict(value=function(b), low=low, high=high, people=len(b))
    return out
