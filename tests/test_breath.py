"""Checks of the breath reader."""
import numpy as np
import pytest

from breath.reader import read_change
from breath.shapes import organ_shape
from breath.train import explained, lung_change, three_years


@pytest.fixture(scope="module")
def scans():
    """First and last scan of the people the reader never saw."""
    years = three_years("exam")
    return years[0], years[2]


def test_shape_of_a_ball():
    z, y, x = np.ogrid[-30:31, -30:31, -30:31]
    ball = organ_shape(z**2 + y**2 + x**2 <= 25**2, (1, 1, 1))
    assert ball["Elongation"] == pytest.approx(1, abs=0.01)
    assert ball["Flatness"] == pytest.approx(1, abs=0.01)
    assert ball["Maximum_3D_Diameter_of_a_Mesh"] == pytest.approx(51, abs=1)
    assert ball["Volume_of_Mesh"] == pytest.approx(4 / 3 * np.pi * 25**3, rel=0.03)
    assert 0.9 < ball["Sphericity"] <= 1


def test_shape_knows_the_size_of_a_voxel():
    """The same organ in thin and in thick slices has the same shape."""
    z, y, x = np.ogrid[-60:61, -30:31, -30:31]
    long_egg = (z / 50) ** 2 + (y / 25) ** 2 + (x / 25) ** 2 <= 1
    thin = organ_shape(long_egg, (1, 1, 1))
    thick = organ_shape(long_egg[::2], (2, 1, 1))
    assert thin["Elongation"] == pytest.approx(0.5, abs=0.01)
    for name, value in thin.items():
        assert thick[name] == pytest.approx(value, rel=0.03), name


def test_same_heart_means_same_breath(scans):
    first, _ = scans
    assert np.allclose(read_change(first, first), 0)


def test_swapping_the_scans_flips_the_sign(scans):
    first, last = scans
    assert np.allclose(read_change(first, last), -read_change(last, first))


def test_the_heart_explains_two_thirds(scans):
    first, last = scans
    real, reading = lung_change(first, last), read_change(first, last)
    assert len(real) == 2088
    assert explained(real, reading) == pytest.approx(0.66, abs=0.006)

    big = np.abs(real) > 0.10
    assert np.mean(np.sign(real[big]) == np.sign(reading[big])) == pytest.approx(0.96, abs=0.006)


def test_the_heart_of_somebody_else_knows_nothing(scans):
    first, last = scans
    real, reading = lung_change(first, last), read_change(first, last)
    assert explained(real, np.roll(reading, 1)) < 0


def test_nobody_is_in_both_parts(scans):
    learned_from = three_years("learn")[0].index
    assert len(learned_from) == 3132
    assert not set(learned_from) & set(scans[0].index)
