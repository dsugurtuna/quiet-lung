"""The patchiness score, and the simple rivals that go next to it.

Patchiness is one number. Take the tissue that looks healthy. Remove what the
position in the chest and the vessels explain. Measure how uneven the rest is.
"""
from pathlib import Path

import numpy as np
from scipy import ndimage as ndi

from .grid import SHAPE, STEP_MM
from .lungs import FACES

BIG_VESSELS = np.load(Path(__file__).with_name("anatomy.npz"))["big_vessels"]

# Quarter limits. They come from 529 people in the open French half and never moved.
QUARTERS = (0.0112, 0.0137, 0.0165)


def dense_spots(density, where, limit, voxel_ml, smallest_ml=0.3):
    """Dense tissue in pieces larger than 0.3 ml: pneumonia, scars, tumours, clots."""
    dense = (density > limit) & where
    labels, count = ndi.label(dense, structure=FACES)
    size = np.bincount(labels.ravel(), minlength=count + 1) * voxel_ml
    size[0] = 0
    return dense & (size > smallest_ml)[labels]


def _smooth_inside(image, lung, width):
    weight = np.maximum(ndi.gaussian_filter(lung.astype(np.float32), width), 0.05)
    return ndi.gaussian_filter(image, width) / weight


def _known_reasons(grid, tissue):
    """Everything that makes healthy lung uneven for a normal reason."""
    lung, depth = grid["lung"], grid["depth"][tissue]
    slices = np.where(lung.any((1, 2)))[0]
    rows = np.where(lung.any((0, 2)))[0]
    z, y, _ = np.indices(lung.shape, sparse=True)
    height = np.broadcast_to((z - slices[0]) / np.ptp(slices), lung.shape)[tissue]
    back = np.broadcast_to((y - rows[0]) / np.ptp(rows), lung.shape)[tissue]
    left = left_lung()[tissue]
    deep = np.minimum(depth, 40) / 40
    middle = np.minimum(grid["from_middle"][tissue], 80) / 80

    # Vessels: what the 10 mm median removed, at the point, near it and around it.
    fine = np.where(lung, grid["density"] - grid["median"], 0)
    fine = np.clip(fine, 0, None).astype(np.float32)
    here = fine[tissue]
    near = _smooth_inside(fine, lung, 1)[tissue]
    around = _smooth_inside(fine, lung, 2.5)[tissue]
    return np.column_stack(
        [
            np.ones(tissue.sum()),
            height, back, back**2, deep, np.exp(-depth / 8), left, left * height,
            height**2, height * back, back**3, height**3, height * back**2,
            middle, middle**2,
            near, around, here, near**2, around**2,
        ]
    )


def left_lung():
    """True on the left side of the common grid."""
    return np.broadcast_to(np.arange(SHAPE[2]) >= 52, SHAPE)


def healthy_tissue(grid):
    """Grid points that look healthy: dark, and more than 16 mm from any dense spot."""
    spacing = grid["scale"] * STEP_MM
    voxel_ml = float(np.prod(spacing)) / 1000
    where = grid["inner"] & (grid["from_middle"] > 28) & ~BIG_VESSELS
    spots = dense_spots(grid["median"], where, 0.30, voxel_ml)
    if spots.any():
        distance = ndi.distance_transform_edt(~spots, sampling=spacing)
    else:
        distance = np.full(SHAPE, 99.0)
    return where & (distance > 16) & (grid["median"] < 0.27)


def leftover(grid, tissue):
    """Density of the healthy tissue minus what the known reasons explain."""
    reasons = _known_reasons(grid, tissue)
    density = grid["median"][tissue]
    weights = np.linalg.lstsq(reasons, density, rcond=None)[0]
    return density - reasons @ weights


def patchiness(grid):
    """The score for both lungs, and for each lung alone.

    A score is None when there is too little healthy looking tissue to measure.
    """
    tissue = healthy_tissue(grid)
    if tissue.sum() < 700:
        return dict(patchiness=None, right=None, left=None)
    rest = leftover(grid, tissue)
    on_left = left_lung()[tissue]
    return dict(
        patchiness=float(rest.std()),
        right=float(rest[~on_left].std()) if (~on_left).sum() > 250 else None,
        left=float(rest[on_left].std()) if on_left.sum() > 250 else None,
    )


def quarter(score):
    """1 is the most even quarter, 4 the patchiest."""
    return int(np.searchsorted(QUARTERS, score, side="right")) + 1


def simple_measures(grid):
    """The rivals: lung size, density, and how much is clearly damaged."""
    voxel_ml = float(np.prod(grid["scale"] * STEP_MM)) / 1000
    where = grid["inner"] & (grid["from_middle"] > 28) & ~BIG_VESSELS
    out = dict(
        lung_ml=float(grid["lung"].sum() * voxel_ml),
        mean_density=float(grid["blurred"][grid["lung"]].mean()),
        noise_soft=grid["noise_soft"],
        noise_lung=grid["noise_lung"],
    )
    for name, limit in (("dense30_ml", 0.30), ("dense40_ml", 0.40), ("dense55_ml", 0.55)):
        out[name] = float(dense_spots(grid["median"], where, limit, voxel_ml).sum() * voxel_ml)
    spots = dense_spots(grid["median"], where, 0.30, voxel_ml)
    big_enough = spots.sum() * voxel_ml >= 2
    out["dense30_mean"] = float(grid["median"][spots].mean()) if big_enough else float("nan")
    tissue = healthy_tissue(grid)
    if tissue.any():
        out["healthy_ml"] = float(tissue.sum() * voxel_ml)
        # Emphysema shows up as air: density under 0.05 is below -950 HU.
        out["emphysema_share"] = float((grid["median"][tissue] < 0.05).mean())
    return out
