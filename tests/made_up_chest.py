"""A made-up chest: a soft body with two lungs in it. 2 mm voxels, HU.

Head up, back at the end of y, the patient's left at the end of x.
"""
import numpy as np
from scipy import ndimage as ndi

SHAPE = (150, 130, 180)
RIGHT, LEFT = 55, 125  # middle of each lung, along x
RADII = (62, 45, 30)  # half height, half depth, half width of a lung, in voxels
LUNG_ML = 2 * 4 / 3 * np.pi * np.prod(RADII) * 0.008


def _egg(middle, radii):
    z, y, x = np.ogrid[: SHAPE[0], : SHAPE[1], : SHAPE[2]]
    return (
        ((z - middle[0]) / radii[0]) ** 2
        + ((y - middle[1]) / radii[1]) ** 2
        + ((x - middle[2]) / radii[2]) ** 2
    ) < 1


def lungs():
    return _egg((75, 65, RIGHT), RADII), _egg((75, 65, LEFT), RADII)


def chest(patches=0.0, tilt=0.0, spot=False, sick=False, size_mm=14, seed=3):
    """Make one chest.

    patches  how uneven the lung is, in HU
    tilt     how much denser the back is than the front, in HU
    spot     put one round 4 cm spot in the right lung
    sick     fill both lungs with dense tissue, only a small dark part is left
    """
    rng = np.random.default_rng(seed)
    volume = np.full(SHAPE, -1000, np.float32)
    volume[_egg((75, 65, 90), (400, 60, 84))] = 40
    right, left = lungs()
    lung = right | left

    uneven = ndi.gaussian_filter(rng.standard_normal(SHAPE), size_mm / 2 / 2.355)
    uneven *= patches / uneven[lung].std()
    back = (np.arange(SHAPE[1]) - 65)[None, :, None] / 90
    volume[lung] = (-860 + uneven + tilt * back)[lung]
    if spot:
        volume[_egg((75, 65, RIGHT), (10, 10, 10))] = 30
    if sick:
        volume[lung & (np.arange(SHAPE[0])[:, None, None] < 125)] = -550
    return volume + rng.normal(0, 8, SHAPE).astype(np.float32)
