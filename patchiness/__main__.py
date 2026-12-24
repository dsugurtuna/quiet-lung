"""Score one chest CT:   python -m patchiness path/to/scan

The scan is a folder with one DICOM series, or a .nii, .nii.gz or .mha file.
"""
import argparse
import json
import sys

from . import measure, quarter
from .read_scan import read_scan

PLACE = {1: "the most even quarter", 2: "the second quarter", 3: "the third quarter", 4: "the patchiest quarter"}


def main():
    parser = argparse.ArgumentParser(prog="patchiness", description=__doc__.split("\n")[0])
    parser.add_argument("scan", help="a DICOM folder, or a .nii, .nii.gz or .mha file")
    parser.add_argument("--json", action="store_true", help="print every number as JSON")
    args = parser.parse_args()
    try:
        volume, step = read_scan(args.scan)
        numbers = measure(volume)
    except (OSError, ValueError) as problem:
        sys.exit(f"Could not measure this scan: {problem}")

    numbers["slice_step_mm"] = round(step, 2)
    if args.json:
        print(json.dumps(numbers, indent=2))
        return
    score = numbers["patchiness"]
    if score is None:
        print("There is too little healthy looking lung in this scan to measure.")
        return
    print(f"Patchiness            {score:.4f}  ({PLACE[quarter(score)]} of the first French group)")
    print(f"Right lung, left lung {numbers['right'] or float('nan'):.4f}, {numbers['left'] or float('nan'):.4f}")
    print(f"Lung size             {numbers['lung_ml'] / 1000:.1f} litres")
    print(f"Dense tissue          {numbers['dense30_ml']:.0f} ml")
    print(f"Emphysema             {100 * numbers['emphysema_share']:.1f}% of the healthy looking part")
    if step > 3:
        print(f"Note: the slices are {step:.1f} mm apart. The number is less sure with thick slices.")
    print("This is a research number. It tells groups apart. It does not tell one person's future.")


if __name__ == "__main__":
    main()
