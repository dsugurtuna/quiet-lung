"""Did the lung shrink, or was the breath smaller?

    python -m breath first_masks second_masks

Each folder holds organ masks of one scan, made by TotalSegmentator 1.5. The
reader needs the five heart parts and the pulmonary artery. If the five lung
lobes are there too, it also says how much of the change is left.
"""
import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from .reader import percent, read_change
from .shapes import HEART, organ_shape

FILES = {
    "Left atrium": "heart_atrium_left",
    "Left ventricle of heart": "heart_ventricle_left",
    "Myocardium": "heart_myocardium",
    "Right atrium": "heart_atrium_right",
    "Right ventricle of heart": "heart_ventricle_right",
    "Pulmonary artery": "pulmonary_artery",
}
LOBES = [
    "lung_upper_lobe_left",
    "lung_lower_lobe_left",
    "lung_upper_lobe_right",
    "lung_middle_lobe_right",
    "lung_lower_lobe_right",
]
USUAL_ERROR = 7  # percent, one standard deviation, from the exam


def read_mask(folder, name):
    import SimpleITK as sitk

    for ending in (".nii.gz", ".nii"):
        path = Path(folder) / (name + ending)
        if path.exists():
            image = sitk.ReadImage(str(path))
            return sitk.GetArrayFromImage(image) > 0, image.GetSpacing()[::-1]
    return None, None


def heart_shapes(folder):
    row = {}
    for organ in HEART:
        mask, spacing = read_mask(folder, FILES[organ])
        if mask is None:
            raise FileNotFoundError(f"{folder} has no {FILES[organ]}.nii.gz")
        row.update({f"{organ}|{k}": v for k, v in organ_shape(mask, spacing).items()})
    return pd.DataFrame([row])


def lung_ml(folder):
    total = 0.0
    for name in LOBES:
        mask, spacing = read_mask(folder, name)
        if mask is None:
            return None
        total += mask.sum() * np.prod(spacing) / 1000
    return total


def main():
    parser = argparse.ArgumentParser(
        prog="breath", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("first", help="folder with the masks of the first scan")
    parser.add_argument("second", help="folder with the masks of the second scan")
    args = parser.parse_args()
    try:
        reading = float(read_change(heart_shapes(args.first), heart_shapes(args.second))[0])
    except (OSError, ValueError) as problem:
        sys.exit(f"Could not read the breath: {problem}")

    print(f"From the heart alone: the lungs should look {percent(reading):+.0f}% in size.")
    before, after = lung_ml(args.first), lung_ml(args.second)
    if before and after:
        real = np.log(after / before)
        print(f"Measured on the lungs: {percent(real):+.0f}% ({before / 1000:.2f} to {after / 1000:.2f} litres).")
        print(f"Left after taking out the breath: {percent(real - reading):+.0f}%.")
    print(f"The reading is usually off by about {USUAL_ERROR}%. A smaller change than that means nothing.")
    print("This is a research tool. Fluid around the lung fools the heart. A stiff lung may do that too.")


if __name__ == "__main__":
    main()
