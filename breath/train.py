#!/usr/bin/env python3
"""Teach the breath reader on 60% of the people and check it on the other 40%.

    python breath/train.py

Writes breath/weights.json and tables/breath_exam.csv, and prints the check.
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from breath.reader import WEIGHTS, as_change, as_inputs, percent, read_change  # noqa: E402
from breath.shapes import INPUTS  # noqa: E402

TABLES = HERE.parent / "tables"
PAIRS = ((0, 1), (1, 2), (0, 2))
RIDGE = 900.0
DOUBLE = np.log(2)


def three_years(part):
    """People of one part with a scan in all three years, one table per year."""
    scans = pd.read_csv(TABLES / "breath_scans.csv.gz", dtype={"person": str})
    scans = scans[(scans.part == part) & (scans.lung_ml > 0)]
    scans = scans[scans[INPUTS].notna().mean(axis=1) > 0.5]
    years = {y: scans[scans.year == y].set_index("person") for y in (0, 1, 2)}
    people = years[0].index.intersection(years[1].index).intersection(years[2].index)
    return {y: table.loc[people] for y, table in years.items()}


def lung_change(first, second):
    change = np.log(second.lung_ml.to_numpy() / first.lung_ml.to_numpy())
    return np.clip(change, -DOUBLE, DOUBLE)


def learn(years):
    """Ridge regression on every pair of years. No constant, so no change reads as no change."""
    x = {y: as_inputs(t) for y, t in years.items()}
    scale = 1.4826 * np.nanmedian(np.abs(x[2] - x[0]), axis=0)
    a = np.concatenate([as_change(x[i], x[j], scale) for i, j in PAIRS])
    b = np.concatenate([lung_change(years[i], years[j]) for i, j in PAIRS])
    weights = np.linalg.solve(a.T @ a + RIDGE * np.eye(a.shape[1]), a.T @ b)
    return scale, weights


def explained(real, reading):
    return 1 - np.var(real - reading) / np.var(real)


def spread(real, reading, function, repeats=2000, seed=20):
    """95% range of a number, from drawing the people again and again."""
    rng = np.random.default_rng(seed)
    draws = (rng.integers(0, len(real), len(real)) for _ in range(repeats))
    return np.percentile([function(real[i], reading[i]) for i in draws], [2.5, 97.5])


def main():
    years = three_years("learn")
    scale, weights = learn(years)
    note = "Learned on NLST people (part = learn). Order: scale, then weights, one per input."
    WEIGHTS.write_text(
        json.dumps(
            dict(
                note=note,
                people=len(years[0]),
                inputs=INPUTS,
                scale=[round(float(v), 8) for v in scale],
                weights=[round(float(v), 8) for v in weights],
            ),
            indent=1,
        )
        + "\n"
    )
    print(f"Learned on {len(years[0]):,} people.")

    exam = three_years("exam")
    first, last = exam[0], exam[2]
    real, reading = lung_change(first, last), read_change(first, last)
    low, high = spread(real, reading, explained)
    print(f"Checked on {len(real):,} other people, two years apart.")
    print(f"The heart explains {100 * explained(real, reading):.0f}% ({100 * low:.0f} to {100 * high:.0f}) of the change in lung size.")
    big = np.abs(real) > 0.10
    print(f"{big.sum()} people changed by more than 10%. The heart got the direction right in {100 * np.mean(np.sign(real) == np.sign(reading), where=big):.0f}%.")
    print(f"Usual change: {100 * real.std():.1f}%. After taking out the heart reading: {100 * (real - reading).std():.1f}%.")
    same = (first.scanner.to_numpy() == last.scanner.to_numpy()) & (first.kernel.to_numpy() == last.kernel.to_numpy())
    print(f"Same scanner and kernel both times ({same.sum()} people): {100 * explained(real[same], reading[same]):.0f}%.")
    other = np.random.default_rng(1).permutation(len(real))
    print(f"With the heart of somebody else: correlation {np.corrcoef(real, reading[other])[0, 1]:.2f}. With the right heart: {np.corrcoef(real, reading)[0, 1]:.2f}.")
    pd.DataFrame(
        dict(
            person=first.index,
            real_change_percent=percent(real).round(2),
            heart_reading_percent=percent(reading).round(2),
        )
    ).to_csv(TABLES / "breath_exam.csv", index=False)


if __name__ == "__main__":
    main()
