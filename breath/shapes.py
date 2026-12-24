"""Eleven shape numbers of one organ, from its mask.

These follow the shape numbers of pyradiomics, because the open tables were made
with it. No scan brightness goes in, only where the organ is.
"""
import numpy as np
from scipy.spatial import ConvexHull
from scipy.spatial.distance import pdist
from skimage.measure import marching_cubes

NAMES = [
    "Elongation",
    "Flatness",
    "Least_Axis_in_3D_Length",
    "Major_Axis_in_3D_Length",
    "Maximum_3D_Diameter_of_a_Mesh",
    "Minor_Axis_in_3D_Length",
    "Sphericity",
    "Surface_Area_of_Mesh",
    "Surface_to_Volume_Ratio",
    "Volume_from_Voxel_Summation",
    "Volume_of_Mesh",
]
HEART = [
    "Left atrium",
    "Left ventricle of heart",
    "Myocardium",
    "Right atrium",
    "Right ventricle of heart",
    "Pulmonary artery",
]
# These change with size, so the reader uses their logarithm.
WITH_SIZE = set(NAMES) - {"Elongation", "Flatness", "Sphericity"}
INPUTS = [f"{organ}|{name}" for organ in HEART for name in NAMES]


def organ_shape(mask, spacing):
    """Return the eleven numbers. mask is (z, y, x), spacing is in mm, same order."""
    mask = np.asarray(mask, bool)
    if mask.sum() < 50:
        return dict.fromkeys(NAMES, float("nan"))
    spacing = np.asarray(spacing, float)
    where = [np.where(mask.any(axes))[0] for axes in ((1, 2), (0, 2), (0, 1))]
    small = np.pad(mask[tuple(slice(w[0], w[-1] + 1) for w in where)], 1)

    # The surface runs halfway between voxels in and out of the organ.
    points, faces, _, _ = marching_cubes(
        small.astype(np.float32), 0.5, spacing=tuple(spacing), method="lorensen"
    )
    a, b, c = (points[faces[:, i]].astype(float) for i in range(3))
    surface = np.linalg.norm(np.cross(b - a, c - a), axis=1).sum() / 2
    volume = abs(np.einsum("ij,ij->i", a, np.cross(b, c)).sum()) / 6
    longest = pdist(points[ConvexHull(points).vertices]).max()

    # Length, width and thickness come from the spread of the voxels.
    places = np.argwhere(small) * spacing
    places = places - places.mean(0)
    least, middle, most = np.sqrt(np.linalg.eigvalsh(places.T @ places / len(places)).clip(0))
    return {
        "Elongation": middle / most,
        "Flatness": least / most,
        "Least_Axis_in_3D_Length": 4 * least,
        "Major_Axis_in_3D_Length": 4 * most,
        "Maximum_3D_Diameter_of_a_Mesh": longest,
        "Minor_Axis_in_3D_Length": 4 * middle,
        "Sphericity": (36 * np.pi * volume**2) ** (1 / 3) / surface,
        "Surface_Area_of_Mesh": surface,
        "Surface_to_Volume_Ratio": surface / volume,
        "Volume_from_Voxel_Summation": float(mask.sum() * spacing.prod()),
        "Volume_of_Mesh": volume,
    }
