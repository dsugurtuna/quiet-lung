"""Cancer exams: does patchiness say who dies earlier?

Netherlands: lung cancer, scan before radiation (NSCLC-Radiomics).
United States: lung cancer, people who had surgery (NSCLC Radiogenomics) and people
who had radiation (ACRIN 6668). The two are tested alone and then joined.
United States, mixed cancers: kidney, lung, ovary, liver and others (TCGA, CPTAC).
There a person is only compared with people who have the same kind of cancer.
"""
from pathlib import Path

import numpy as np
import pandas as pd

from .stats import (
    c_index, cox, independent, rank_score, relative_spread, small_weights_cox, together,
)

TABLES = Path(__file__).parent.parent / "tables"
NETHERLANDS = [
    "age", "tumour_ml", "lung_ml", "dense30_ml", "dense40_ml", "dense55_ml",
    "mean_density", "dense30_mean",
]
STAGING = ["t_stage", "n_stage", "stage", "histology"]
SCANNER = ["noise_soft", "noise_lung", "slice_step_mm"]  # held equal in the US from the start
US = ["age", "male", "lung_ml", "dense30_ml"] + SCANNER
US_STAGING = {
    "US, surgery": ["t_stage_number", "n_stage_number", "t_stage_missing", "veterans_hospital"],
    "US, radiation": ["stage_3b", "performance_status"],
    "US, mixed cancers": ["stage_number", "stage_missing"],
}
LUNG_CANCER = ("Netherlands", "US, surgery", "US, radiation")


def large_enough(t):
    """A score, some follow up, both lungs in the picture, and slices of 5 mm or less."""
    keep = t.patchiness.notna() & (t.days > 0) & (t.lung_ml >= 1500) & (t.slice_step_mm <= 5.01)
    return t[keep].reset_index(drop=True)


def netherlands():
    t = pd.read_csv(TABLES / "cancer_netherlands.csv", dtype={c: str for c in STAGING})
    t["relative_spread"] = relative_spread(t)
    return t[t.patchiness.notna()].reset_index(drop=True)


def united_states():
    t = pd.read_csv(TABLES / "cancer_us.csv")
    t["relative_spread"] = relative_spread(t)
    return {name: g.reset_index(drop=True) for name, g in large_enough(t).groupby("group")}


def mixed():
    """The mixed cancers. One person is out, because the note also needed another measure."""
    t = pd.read_csv(TABLES / "cancer_mixed.csv")
    t["relative_spread"] = relative_spread(t)
    return large_enough(t[t.left_out == 0])


def every_group():
    """The four groups by name."""
    us = united_states()
    return {
        "Netherlands": netherlands(),
        "US, surgery": us["surgery"],
        "US, radiation": us["radiation"],
        "US, mixed cancers": mixed(),
    }


def netherlands_controls(t, extra=()):
    """Age, sex, stage, tumour type, hand-drawn tumour size, dense tissue, lung size."""
    columns = [rank_score(t[c].fillna(t[c].median())) for c in NETHERLANDS + list(extra)]
    groups = pd.get_dummies(t[STAGING].fillna("nan")).astype(float)
    groups = groups.loc[:, (groups.sum() >= 8) & (groups.sum() <= len(t) - 8)]
    parts = columns + [columns[0] ** 2, t.male] + [groups[c] for c in groups]
    return independent(np.column_stack(parts))


def us_controls(t, name, extra=()):
    """Age, sex, stage, dense tissue, lung size, noise, slices, hospital or fitness."""
    columns = []
    for c in US + US_STAGING[name] + list(extra):
        x = t[c].astype(float)
        x = x.fillna(0 if c.endswith("_ml") else x.median())
        many = x.nunique() > 12
        columns.append(rank_score(x) if many else (x - x.mean()) / max(x.std(), 1e-9))
    columns.append(rank_score(t.age.fillna(t.age.median())) ** 2)
    return independent(np.column_stack(columns))


def controls(t, name, extra=()):
    return netherlands_controls(t, extra) if name == "Netherlands" else us_controls(t, name, extra)


def kinds(t):
    """The kind of cancer of each person, as numbers. None when a group has only one kind."""
    return pd.factorize(t.cancer)[0] if "cancer" in t else None


def exam(name, t, measure="patchiness", extra=(), last_day=None):
    known = t[measure].notna().to_numpy()
    if name == "Netherlands":  # ranks of the controls come from the whole group here
        x, t = controls(t, name, extra)[known], t[known]
    else:
        t = t[known].reset_index(drop=True)
        x = controls(t, name, extra)
    return cox(t.days, t.died, x, t[measure], last_day, kinds(t))


def every_exam(**options):
    """Each group alone, and the groups joined.

    The mixed group has no `opposite_lung`: most of its tumours are not in the lung.
    """
    measure = options.get("measure", "patchiness")
    out = {name: exam(name, t, **options) for name, t in every_group().items() if measure in t}
    out["US lung cancer together"] = together([out["US, surgery"], out["US, radiation"]])
    out["lung cancer together"] = together([out[name] for name in LUNG_CANCER])
    if "US, mixed cancers" in out:
        four = [out[name] for name in (*LUNG_CANCER, "US, mixed cancers")]
        out["all cancer together"] = together(four)
    return out


def raw_exams():
    """Each group with nothing held equal, and the four joined.

    In the mixed group a person is still only compared with people of the same kind.
    """
    out = {
        name: cox(t.days, t.died, np.empty((len(t), 0)), t.patchiness, groups=kinds(t))
        for name, t in every_group().items()
    }
    out["all cancer together"] = together(list(out.values()))
    return out


def by_kind():
    """The mixed group again, for each kind of cancer with enough deaths, and for the rest."""
    t = mixed()
    big = ["ovary", "lung", "kidney, clear cell"]
    parts = {kind: t.cancer == kind for kind in big}
    parts["all other kinds"] = ~t.cancer.isin(big)
    parts["everybody but lung cancer"] = t.cancer != "lung"
    return {name: exam("US, mixed cancers", t[keep].reset_index(drop=True)) for name, keep in parts.items()}


def ranking(repeats=5, folds=10):
    """Chance to rank two people right, without and with patchiness.

    Everybody is ranked by a model that has not seen them. 0.5 is a coin toss.
    """
    out = {}
    for name, t in every_group().items():
        base = controls(t, name)
        days, died = t.days.to_numpy(float), t.died.to_numpy()
        scores = []
        for x in (base, np.column_stack([base, rank_score(t.patchiness)])):
            values = []
            for seed in range(repeats):
                fold = np.random.default_rng(seed).permutation(len(t)) % folds
                guess = np.zeros(len(t))
                for k in range(folds):
                    learn = fold != k
                    guess[~learn] = x[~learn] @ small_weights_cox(days[learn], died[learn], x[learn])
                values.append(c_index(days, died, guess, kinds(t)))
            scores.append(float(np.mean(values)))
        out[name] = dict(controls=scores[0], with_patchiness=scores[1])
    return out


def alone():
    """How well patchiness ranks people with no help. 0.5 is a coin toss."""
    return {name: c_index(t.days, t.died, t.patchiness, kinds(t)) for name, t in every_group().items()}


def by_quarter():
    """People and deaths, from the most even to the patchiest quarter."""
    out = {}
    for name, t in every_group().items():
        step = pd.qcut(t.patchiness, 4, labels=False)
        out[name] = [(int((step == q).sum()), int(t.died[step == q].sum())) for q in range(4)]
    return out
