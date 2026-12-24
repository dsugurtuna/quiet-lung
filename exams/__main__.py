"""Run every exam again from the open tables:   python -m exams

Prints the numbers of the README and writes them to tables/results.csv.
"""
from functools import partial
from pathlib import Path

import pandas as pd

from . import cancer, covid, heartbeat, trap
from .stats import together

OUT = Path(__file__).parent.parent / "tables" / "results.csv"
SCANNER = "scanner noise and slice step held equal"
RIVALS = {
    "emphysema_share": "share of emphysema",
    "healthy_density": "middle density of the healthy part",
    "plain_spread": "spread with nothing taken out",
    "relative_spread": "that spread divided by the middle density",
}


def show(name, r):
    print(f"  {name:<44}{r['ratio']:5.2f} ({r['low']:.2f} to {r['high']:.2f})  z {r['z']:.1f}  {r['people']} people, {r['events']} events")


def covid_exams(rows):
    print("Covid. Odds of a breathing machine or death, for one step more patchiness")
    load = {"France, locked half": partial(covid.france, "locked"), "New York": covid.new_york}
    groups = {name: load[name]() for name in load}
    for name, (table, outcome) in groups.items():
        r = covid.main_exam(table, outcome)
        show(name, r)
        rows.append(dict(exam=name, question="main", **r))
        r = covid.raw_exam(table, outcome)
        show("  nothing held equal", r)
        rows.append(dict(exam=name, question="nothing held equal", **r))
        r = covid.main_exam(table, outcome, extra=cancer.SCANNER)
        show(f"  {SCANNER}", r)
        rows.append(dict(exam=name, question=SCANNER, **r))
        order = covid.ranking(table, outcome)
        frozen = covid.frozen_model(table, outcome)
        print(f"    ranking without and with patchiness {order['controls']:.3f}, {order['with_patchiness']:.3f}"
              f"  (model learned in France, not changed: {frozen['controls']:.3f}, {frozen['with_patchiness']:.3f})")
        parts = covid.by_quarter(table, outcome)
        print("    bad outcomes, most even quarter to patchiest: " + ", ".join(f"{bad} of {people}" for people, bad in parts))
        for end, score in {"min": "most even", "max": "patchiest"}.items():
            everybody, all_outcomes = load[name](no_score=end)
            question = f"everybody, no score counts as {score}"
            r = covid.main_exam(everybody, all_outcomes)
            show(f"  {question}", r)
            rows.append(dict(exam=name, question=question, **r))
        people, bad = len(everybody) - len(table), all_outcomes.sum() - outcome.sum()
        print(f"    bad outcomes among the people with no score: {bad} of {people}")
    print("  both groups together, patchiness and another way to measure uneven:")
    for measure, question in {"patchiness": "main", "relative_spread": f"rival: {RIVALS['relative_spread']}"}.items():
        r = together([covid.main_exam(*group, measure=measure) for group in groups.values()])
        show("  " + (measure if question == "main" else RIVALS[measure]), r)
        rows.append(dict(exam="both Covid groups together", question=question, **r))


def cancer_exams(rows):
    print("\nCancer. Rate of death, for one step more patchiness")
    questions = {
        "main": {},
        "lung without the tumour": dict(measure="opposite_lung"),
        "emphysema held equal": dict(extra=("emphysema_share",)),
        SCANNER: dict(extra=cancer.SCANNER),
        "first year only": dict(last_day=365.25),
    }
    for question, options in questions.items():
        print(f"  {question}:")
        for name, r in cancer.every_exam(**options).items():
            show("  " + name, r)
            rows.append(dict(exam=name, question=question, **r))
    print("  nothing held equal:")
    for name, r in cancer.raw_exams().items():
        show("  " + name, r)
        rows.append(dict(exam=name, question="nothing held equal", **r))
    print("  the mixed cancers, one kind at a time:")
    for name, r in cancer.by_kind().items():
        show("  " + name, r)
        rows.append(dict(exam="US, mixed cancers", question=f"only {name}", **r))
    print("  simple rivals in place of patchiness, all cancer together:")
    for measure, name in RIVALS.items():
        r = cancer.every_exam(measure=measure)["all cancer together"]
        show("  " + name, r)
        rows.append(dict(exam="all cancer together", question=f"rival: {name}", **r))
    print("  chance to rank two people right (0.5 is a coin toss):")
    alone = cancer.alone()
    for name, r in cancer.ranking().items():
        print(f"    {name:<19}patchiness alone {alone[name]:.2f}, everything else {r['controls']:.3f}, both {r['with_patchiness']:.3f}")
    print("  share who died, most even quarter to patchiest, nothing held equal:")
    for name, parts in cancer.by_quarter().items():
        print(f"    {name:<19}" + ", ".join(f"{100 * dead / people:.0f}%" for people, dead in parts))


def small_exams():
    print("\nHeartbeat. HU for every mm the heart gets wider")
    for name, r in heartbeat.all_tissues().items():
        print(f"  {name:<12}{r['gain']:+.2f} ({r['low']:+.2f} to {r['high']:+.2f})  {r['people']} people")
    print("\nThe trap. The lung that is relatively big on the first scan is said to shrink more")
    found = trap.results()
    for name, text in {
        "from_first_scan": "right, change counted from the first scan",
        "from_second_scan": "right, change counted from the second scan",
        "real_share": "share of the two year change that is real",
    }.items():
        r = found[name]
        print(f"  {text:<44}{100 * r['value']:.0f}% ({100 * r['low']:.0f} to {100 * r['high']:.0f})  {r['people']} people")


def main():
    rows = []
    covid_exams(rows)
    cancer_exams(rows)
    small_exams()
    table = pd.DataFrame(rows).drop(columns=["estimate", "error"])
    table.to_csv(OUT, index=False, float_format="%.4f")
    print(f"\nWrote tables/{OUT.name}")


if __name__ == "__main__":
    main()
