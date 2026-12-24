"""Covid exams: does patchiness say who gets very ill?

France, locked half: a breathing machine or death within a month (STOIC).
New York: a breathing machine or death (Stony Brook).

The controls are age, age squared, sex, lung size, mean lung density, the amount
of dense tissue at three limits and how dense it is. People who already had a
tube in the windpipe on the first scan are out.
"""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.model_selection import StratifiedKFold

from .stats import auc, logistic, rank_score, relative_spread, small_weights

TABLES = Path(__file__).parent.parent / "tables"
CONTROLS = [
    "age", "male", "lung_ml", "dense30_ml", "dense40_ml", "dense55_ml",
    "mean_density", "dense30_mean",
]
QUARTERS = (0.0112, 0.0137, 0.0165)  # from the open French half, never moved


def controls(table, reference=None):
    columns = []
    for name in CONTROLS:
        fill = (lambda s: s.fillna(0)) if name.endswith("_ml") else (lambda s: s)
        from_group = None if reference is None else fill(reference[name])
        columns.append(rank_score(fill(table[name]), from_group))
    return np.column_stack(columns + [columns[0] ** 2])


def with_score(t, no_score):
    """Some people have too little healthy looking tissue for a score. Leave them out, or
    give all of them the most even ("min") or the patchiest ("max") score of the group."""
    if no_score is None:
        t = t[t.patchiness.notna()]
    else:
        t = t.fillna({"patchiness": t.patchiness.agg(no_score)})
    return t.reset_index(drop=True)


def france(half, no_score=None):
    t = pd.read_csv(TABLES / "covid_france.csv")
    t["relative_spread"] = relative_spread(t)
    t = with_score(t[(t.half == half) & (t.tube_in_windpipe == 0)], no_score)
    return t, t.severe.to_numpy()


def new_york(no_score=None):
    t = pd.read_csv(TABLES / "covid_new_york.csv")
    t["relative_spread"] = relative_spread(t)
    t = with_score(t[(t.tube_in_windpipe == 0) & (t.slice_step_mm <= 3)], no_score)
    return t, t.ventilated_or_died.to_numpy()


def main_exam(table, outcome, measure="patchiness", extra=()):
    held = [controls(table)] + [rank_score(table[name]) for name in extra]
    return logistic(outcome, np.column_stack(held), table[measure])


def raw_exam(table, outcome):
    """The same question with nothing held equal."""
    return logistic(outcome, np.empty((len(table), 0)), table.patchiness)


def ranking(table, outcome, repeats=20):
    """AUC of the controls alone, and with patchiness added. Ten-fold, repeated."""
    base = controls(table)
    more = np.column_stack([base, rank_score(table.patchiness)])
    out = []
    for x in (base, more):
        scores = []
        for seed in range(repeats):
            guess = np.zeros(len(outcome))
            for learn, test in StratifiedKFold(10, shuffle=True, random_state=seed).split(x, outcome):
                w = small_weights(x[learn], outcome[learn])
                guess[test] = 1 / (1 + np.exp(-w[0] - x[test] @ w[1:]))
            scores.append(auc(outcome, guess))
        out.append(float(np.mean(scores)))
    return dict(controls=out[0], with_patchiness=out[1])


def frozen_model(table, outcome):
    """Learn on the open French half. Use the model on another group with no change."""
    source, answer = france("open")
    base, target = controls(source), controls(table, source)
    more = np.column_stack([base, rank_score(source.patchiness)])
    more_target = np.column_stack([target, rank_score(table.patchiness, source.patchiness)])
    plain, rich = small_weights(base, answer), small_weights(more, answer)
    return dict(
        controls=auc(outcome, target @ plain[1:]),
        with_patchiness=auc(outcome, more_target @ rich[1:]),
    )


def by_quarter(table, outcome):
    """People and bad outcomes from the most even to the patchiest quarter."""
    step = np.digitize(table.patchiness, QUARTERS)
    return [(int((step == q).sum()), int(outcome[step == q].sum())) for q in range(4)]
