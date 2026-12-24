#!/usr/bin/env python3
"""Pick one scan per person per year and keep only what the breath reader needs.

    python breath/make_table.py --shapes shapes.parquet --index idc_index.parquet

The NLST made up to nine versions of one scan. The rule here is simple. Take the
version with the most slices. If two have the same, take the lower series number.
The result is tables/breath_scans.csv.gz.
"""
import argparse
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from breath.shapes import INPUTS  # noqa: E402

TABLES = HERE.parent / "tables"
LEFT = ["Upper lobe of lung_Left", "Lower lobe of lung_Left"]
RIGHT = ["Upper lobe of lung_Right", "Middle lobe of right lung", "Lower lobe of lung_Right"]


def scan_list(index):
    """CT scans of the NLST with the year, scanner and kernel from their label."""
    columns = [
        "collection_id", "Modality", "StudyInstanceUID", "SeriesNumber",
        "SeriesDescription", "SeriesInstanceUID", "instanceCount",
    ]
    scans = pd.read_parquet(index, columns=columns)
    scans = scans[(scans.collection_id == "nlst") & (scans.Modality == "CT")]
    scans = scans.assign(
        slices=scans.instanceCount.astype(int), number=scans.SeriesNumber.astype(str)
    )
    scans = scans[scans.slices > 40].drop_duplicates(["StudyInstanceUID", "number"])
    # A label looks like this: 1,OPA,GE,LSQX,STANDARD,380,2.5,120,64,0.1,1.5
    parts = scans.SeriesDescription.str.split(",", expand=True)
    return scans.assign(
        year=pd.to_numeric(parts[0], errors="coerce"),
        scanner=parts[2] + " " + parts[3],
        kernel=parts[4],
    )[["StudyInstanceUID", "number", "SeriesInstanceUID", "slices", "year", "scanner", "kernel"]]


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--shapes", required=True, help="output of fetch_shapes.py")
    parser.add_argument("--index", required=True, help="idc_index.parquet")
    args = parser.parse_args()

    shapes = pd.read_parquet(args.shapes)
    shapes["number"] = shapes.source_series_number.astype(str)
    table = shapes.merge(
        scan_list(args.index),
        left_on=["study", "number"],
        right_on=["StudyInstanceUID", "number"],
    )
    table["order"] = pd.to_numeric(table.number, errors="coerce")
    volume = {lobe: table[f"{lobe}|Volume_from_Voxel_Summation"] / 1000 for lobe in LEFT + RIGHT}
    table["left_ml"] = sum(volume[lobe] for lobe in LEFT)
    table["right_ml"] = sum(volume[lobe] for lobe in RIGHT)
    table["lung_ml"] = table.left_ml + table.right_ml
    table = table.sort_values(["person", "year", "slices", "order"], ascending=[True, True, False, True])
    table = table.drop_duplicates(["person", "year"])
    people = pd.read_csv(TABLES / "breath_people.csv", dtype={"person": str})
    table = table.merge(people, on="person")
    table["year"] = table.year.astype(int)
    table = table.rename(columns={"SeriesInstanceUID": "ct_series"})
    keep = ["person", "part", "year", "scanner", "kernel", "slices", "ct_series", "lung_ml", "right_ml", "left_ml"] + INPUTS
    out = TABLES / "breath_scans.csv.gz"
    table[keep].to_csv(out, index=False, float_format="%.6g", compression={"method": "gzip", "mtime": 1})
    print(f"{len(table):,} scans of {table.person.nunique():,} people, wrote {out.name}")


if __name__ == "__main__":
    main()
