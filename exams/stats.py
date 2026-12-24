"""Small statistics helpers that every exam uses."""
import warnings

import numpy as np
import statsmodels.api as sm
from scipy import stats
from statsmodels.duration.hazard_regression import PHReg
from statsmodels.tools.sm_exceptions import ConvergenceWarning


def rank_score(values, reference=None):
    """Turn numbers into ranks, and ranks into a normal score.

    One wild value cannot carry the result this way. A missing value gets 0, the
    middle. With a reference group, the ranks come from that group.
    """
    values = np.asarray(values, float)
    known = values if reference is None else np.asarray(reference, float)
    known = np.sort(known[np.isfinite(known)])
    place = np.searchsorted(known, values, "left") + np.searchsorted(known, values, "right")
    share = np.where(np.isfinite(values), place / 2 / len(known), 0.5)
    return stats.norm.ppf(share.clip(0.001, 0.999))


def relative_spread(table):
    """Uneven in another way: the spread of the density divided by its middle value.

    It is close to the coefficient of variation that John et al. (2024) used.
    """
    return table.plain_spread / table.healthy_density


def summary(estimate, error, people, events):
    """One result: how many times faster per step, with a 95% range and z."""
    return dict(
        people=int(people),
        events=int(events),
        z=float(estimate / error),
        ratio=float(np.exp(estimate)),
        low=float(np.exp(estimate - 1.96 * error)),
        high=float(np.exp(estimate + 1.96 * error)),
        estimate=float(estimate),
        error=float(error),
    )


def logistic(outcome, controls, measure):
    """Odds of the bad outcome for one step (1 SD) more of the measure."""
    x = sm.add_constant(np.column_stack([controls, rank_score(measure)]), has_constant="add")
    fit = sm.Logit(outcome, x).fit(disp=0, maxiter=100)
    return summary(fit.params[-1], fit.bse[-1], len(outcome), np.sum(outcome))


def small_weights(x, outcome, strength=0.3, steps=60):
    """Logistic regression that keeps the weights small (ridge). First weight is the constant."""
    a = np.column_stack([np.ones(len(x)), x])
    pull = np.r_[0.0, np.full(x.shape[1], 1 / strength)]
    w = np.zeros(a.shape[1])
    for _ in range(steps):
        chance = 1 / (1 + np.exp(-a @ w))
        slope = a.T @ (chance - outcome) + pull * w
        curve = (a * (chance * (1 - chance))[:, None]).T @ a + np.diag(pull)
        step = np.linalg.solve(curve, slope)
        w -= step
        if np.abs(step).max() < 1e-10:
            break
    return w


def small_weights_cox(days, died, x, pull=8.0, steps=25):
    """Cox regression that keeps the weights small (ridge). Used only to rank people."""
    order = np.argsort(-days, kind="stable")
    days, died, x = days[order], died[order].astype(float), x[order]
    # People are sorted from the longest follow up to the shortest. So everybody who
    # is still followed on a given day sits before the last person with that day.
    first = np.searchsorted(-days, -days, side="left")
    last = np.searchsorted(-days, -days, side="right") - 1
    w = np.zeros(x.shape[1])
    for _ in range(steps):
        risk = np.exp(np.clip(x @ w, -20, 20))
        total = np.cumsum(risk)[last]
        mean = np.cumsum(risk[:, None] * x, 0)[last] / total[:, None]
        slope = (died[:, None] * (x - mean)).sum(0) - pull * w
        hazard = np.cumsum((died / total)[::-1])[::-1][first]
        curve = (x * (risk * hazard)[:, None]).T @ x - (mean * died[:, None]).T @ mean
        step = np.linalg.solve(curve + pull * np.eye(len(w)), slope)
        w += step
        if np.abs(step).max() < 1e-6:
            break
    return w


def cox(days, died, controls, measure, last_day=None, groups=None):
    """Rate of death for one step (1 SD) more of the measure.

    With groups, a person is only compared with people of the same group.
    """
    days, died = np.asarray(days, float), np.asarray(died, int)
    if last_day is not None:
        died = died * (days <= last_day)
        days = np.minimum(days, last_day)
    x = np.column_stack([controls, rank_score(measure)])
    with warnings.catch_warnings():
        # With very few deaths one of the controls can run off. The measure stays put.
        warnings.simplefilter("ignore", ConvergenceWarning)
        fit = PHReg(days, x, status=died, ties="efron", strata=groups).fit(disp=0)
    return summary(fit.params[-1], fit.bse[-1], len(days), died.sum())


def together(results):
    """Join results from separate groups. Each group counts by how sure it is."""
    estimate = np.array([r["estimate"] for r in results])
    weight = 1 / np.array([r["error"] for r in results]) ** 2
    return summary(
        (weight * estimate).sum() / weight.sum(),
        weight.sum() ** -0.5,
        sum(r["people"] for r in results),
        sum(r["events"] for r in results),
    )


def independent(columns):
    """Same information, but no column repeats another one."""
    columns = columns - columns.mean(0)
    u, size, _ = np.linalg.svd(columns, full_matrices=False)
    return u[:, size > 1e-6 * size[0]] * np.sqrt(len(columns))


def auc(outcome, score):
    """Chance that a person with the bad outcome scores higher than one without."""
    outcome = np.asarray(outcome, bool)
    ranks = stats.rankdata(score)
    bad, good = outcome.sum(), (~outcome).sum()
    return float((ranks[outcome].sum() - bad * (bad + 1) / 2) / (bad * good))


def c_index(days, died, score, groups=None):
    """Chance that the higher score belongs to the person who dies first.

    With groups, both people of a pair come from the same group.
    """
    days, died, score = np.asarray(days), np.asarray(died), np.asarray(score)
    groups = np.zeros(len(days)) if groups is None else np.asarray(groups)
    pairs = right = 0.0
    for i in np.where(died == 1)[0]:
        later = (days > days[i]) & (groups == groups[i])
        pairs += later.sum()
        right += (score[i] > score[later]).sum() + 0.5 * (score[i] == score[later]).sum()
    return float(right / pairs)


def survival(days, died, at):
    """Kaplan-Meier: share of people still alive on the given days."""
    days, died = np.asarray(days, float), np.asarray(died, int)
    alive, steps = 1.0, [(0.0, 1.0)]
    for day in np.unique(days[died == 1]):
        alive *= 1 - ((days == day) & (died == 1)).sum() / (days >= day).sum()
        steps.append((day, alive))
    when, share = np.array(steps).T
    return share[np.searchsorted(when, np.asarray(at, float), "right") - 1]
