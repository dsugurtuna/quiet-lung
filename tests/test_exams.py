"""The open tables must still give the numbers in the README."""
import numpy as np
import pytest

from exams import cancer, covid, heartbeat, trap
from exams.stats import together


def close(result, ratio, low, high, people, events):
    assert result["ratio"] == pytest.approx(ratio, abs=0.006)
    assert result["low"] == pytest.approx(low, abs=0.006)
    assert result["high"] == pytest.approx(high, abs=0.006)
    assert (result["people"], result["events"]) == (people, events)


def test_covid_in_france():
    close(covid.main_exam(*covid.france("locked")), 1.88, 1.37, 2.57, 518, 106)


def test_covid_in_new_york():
    close(covid.main_exam(*covid.new_york()), 2.67, 1.51, 4.71, 175, 32)


def test_the_halves_of_france_do_not_mix():
    open_half, locked_half = covid.france("open")[0], covid.france("locked")[0]
    assert not set(open_half.person) & set(locked_half.person)


def test_quarter_limits_come_from_the_open_half():
    limits = covid.france("open")[0].patchiness.quantile([0.25, 0.5, 0.75])
    assert np.allclose(limits, covid.QUARTERS, atol=0.0001)


def test_people_with_no_score_put_back_in():
    # All of them get the most even score of the group, then all of them the patchiest one.
    close(covid.main_exam(*covid.france("locked", no_score="min")), 1.60, 1.20, 2.11, 584, 134)
    close(covid.main_exam(*covid.france("locked", no_score="max")), 1.46, 1.12, 1.91, 584, 134)
    close(covid.main_exam(*covid.new_york(no_score="min")), 1.48, 0.94, 2.33, 206, 42)
    close(covid.main_exam(*covid.new_york(no_score="max")), 2.80, 1.62, 4.83, 206, 42)


def test_cancer():
    r = cancer.every_exam()
    close(r["Netherlands"], 1.28, 1.12, 1.47, 418, 370)
    close(r["US, surgery"], 1.48, 1.02, 2.14, 187, 56)
    close(r["US, radiation"], 1.40, 1.11, 1.76, 181, 138)
    close(r["US, mixed cancers"], 1.64, 1.26, 2.12, 313, 117)
    close(r["lung cancer together"], 1.33, 1.18, 1.48, 786, 564)
    close(r["all cancer together"], 1.37, 1.24, 1.52, 1099, 681)


def test_nothing_held_equal_points_the_same_way():
    close(covid.raw_exam(*covid.france("locked")), 1.69, 1.34, 2.12, 518, 106)
    close(covid.raw_exam(*covid.new_york()), 2.26, 1.45, 3.52, 175, 32)
    r = cancer.raw_exams()
    close(r["Netherlands"], 1.14, 1.02, 1.27, 418, 370)
    close(r["US, surgery"], 1.55, 1.17, 2.06, 187, 56)
    close(r["US, radiation"], 1.34, 1.11, 1.62, 181, 138)
    close(r["US, mixed cancers"], 1.53, 1.25, 1.89, 313, 117)


def test_mixed_cancers_without_lung_cancer():
    close(cancer.by_kind()["everybody but lung cancer"], 1.55, 1.16, 2.06, 250, 98)


def test_cancer_in_the_lung_without_the_tumour():
    r = cancer.every_exam(measure="opposite_lung")["lung cancer together"]
    close(r, 1.27, 1.14, 1.42, 768, 550)


def test_cancer_with_emphysema_held_equal():
    r = cancer.every_exam(extra=["emphysema_share"])
    close(r["lung cancer together"], 1.34, 1.18, 1.53, 786, 564)
    close(r["all cancer together"], 1.40, 1.25, 1.58, 1099, 681)


def test_scanner_noise_and_slice_step_held_equal():
    close(covid.main_exam(*covid.france("locked"), extra=cancer.SCANNER), 1.89, 1.36, 2.63, 518, 106)
    close(covid.main_exam(*covid.new_york(), extra=cancer.SCANNER), 2.95, 1.56, 5.58, 175, 32)
    r = cancer.every_exam(extra=cancer.SCANNER)
    close(r["Netherlands"], 1.26, 1.07, 1.48, 418, 370)
    # The US exams hold them equal already, so holding them twice changes nothing.
    close(r["US, surgery"], 1.48, 1.02, 2.14, 187, 56)
    close(r["US, radiation"], 1.40, 1.11, 1.76, 181, 138)
    close(r["US, mixed cancers"], 1.64, 1.26, 2.12, 313, 117)


def test_another_way_to_measure_uneven_points_the_same_way():
    groups = covid.france("locked"), covid.new_york()
    close(together([covid.main_exam(*g) for g in groups]), 2.04, 1.55, 2.69, 693, 138)
    r = together([covid.main_exam(*g, measure="relative_spread") for g in groups])
    close(r, 1.47, 1.13, 1.90, 693, 138)
    r = cancer.every_exam(measure="relative_spread")
    close(r["lung cancer together"], 1.28, 1.11, 1.46, 778, 559)
    close(r["all cancer together"], 1.30, 1.16, 1.46, 1087, 674)


def test_heartbeat():
    r = heartbeat.all_tissues()
    assert r["right_lung"]["gain"] == pytest.approx(-0.56, abs=0.006)
    assert r["left_lung"]["gain"] == pytest.approx(-0.45, abs=0.006)
    assert all(abs(r[tissue]["gain"]) < 0.06 for tissue in ("muscle", "fat", "air"))


def test_the_trap():
    r = trap.results()
    assert r["from_first_scan"]["value"] == pytest.approx(0.62, abs=0.006)
    assert r["from_second_scan"]["value"] == pytest.approx(0.50, abs=0.006)
    assert r["real_share"]["value"] == pytest.approx(0.14, abs=0.006)
