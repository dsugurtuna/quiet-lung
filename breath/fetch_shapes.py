#!/usr/bin/env python3
"""Fetch organ shapes for the NLST scans used in the breath study.

The NCI Imaging Data Commons holds TotalSegmentator results for every NLST
scan. For each scan there is a small DICOM report with the shape of each organ
(length, width, volume, surface and so on). This script downloads those
reports for the people in tables/breath_people.csv, reads the numbers and
throws the reports away. No scan images are downloaded.

    python breath/fetch_shapes.py --index idc_index.parquet --out shapes.parquet

The index is the table shipped with the `idc-index-data` package (version
26.0.0 was used here). You need `s5cmd` on your path. About 14 GB passes
through, in small batches, and nothing of it is kept.
"""

from __future__ import annotations

import argparse
import re
import shutil
import struct
import subprocess
import tempfile
from multiprocessing import Pool
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
PEOPLE = HERE.parent / "tables" / "breath_people.csv"

# The eleven shape numbers in each report.
SHAPES = {
    "Elongation",
    "Flatness",
    "Least Axis in 3D Length",
    "Major Axis in 3D Length",
    "Maximum 3D Diameter of a Mesh",
    "Minor Axis in 3D Length",
    "Sphericity",
    "Surface Area of Mesh",
    "Surface to Volume Ratio",
    "Volume from Voxel Summation",
    "Volume of Mesh",
}

# A report is a long list of (name, value) pairs. Two DICOM tags are enough to
# read it: (0008,0104) holds a name and (0040,A30A) holds a number.
PAIR = re.compile(rb"\x08\x00\x04\x01LO(..)|\x40\x00\x0a\xa3DS(..)", re.S)


def read_report(path: Path) -> dict:
    """Return {"organ|shape": number} for one report."""
    raw = Path(path).read_bytes()
    raw = raw[raw.find(b"Imaging Measurements"):]
    out: dict = {"series": Path(path).parent.name}
    organ, side, waiting, name = None, "", None, None
    for m in PAIR.finditer(raw):
        if m.group(1) is not None:
            size = struct.unpack("<H", m.group(1))[0]
            text = raw[m.end():m.end() + size].strip(b" \0").decode("latin1")
            if waiting == "organ":
                organ, side, waiting = text, "", None
            elif waiting == "side":
                side, waiting = "_" + text, None
            elif text == "Finding Site":
                waiting = "organ"
            elif text == "Laterality":
                waiting = "side"
            elif text in SHAPES:
                name = text
        elif name is not None and organ is not None:
            size = struct.unpack("<H", m.group(2))[0]
            key = f"{organ}{side}|{name.replace(' ', '_')}"
            out[key] = float(raw[m.end():m.end() + size].strip(b" \0"))
            name = None
    return out


def fetch_batch(rows: pd.DataFrame, workers: int) -> pd.DataFrame:
    box = Path(tempfile.mkdtemp(prefix="shapes_", dir="/dev/shm" if Path("/dev/shm").exists() else None))
    try:
        jobs = "\n".join(
            f"cp s3://{b}/{u}/* {box}/{u}/" for b, u in zip(rows.aws_bucket, rows.crdc_series_uuid)
        )
        (box / "jobs.txt").write_text(jobs + "\n")
        subprocess.run(
            ["s5cmd", "--no-sign-request", "--numworkers", "64", "--log", "error", "run", str(box / "jobs.txt")],
            check=False,
        )
        files = sorted(box.glob("*/*.dcm"))
        with Pool(workers) as pool:
            return pd.DataFrame(pool.map(read_report, files, chunksize=20))
    finally:
        shutil.rmtree(box, ignore_errors=True)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--index", type=Path, required=True, help="idc_index.parquet from idc-index-data")
    ap.add_argument("--people", type=Path, default=PEOPLE)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--batch", type=int, default=2000)
    ap.add_argument("--workers", type=int, default=4)
    args = ap.parse_args()

    people = set(pd.read_csv(args.people, dtype=str).person)
    cols = ["collection_id", "analysis_result_id", "Modality", "SeriesDescription", "PatientID",
            "StudyInstanceUID", "StudyDate", "aws_bucket", "crdc_series_uuid"]
    index = pd.read_parquet(args.index, columns=cols)
    want = index[
        (index.collection_id == "nlst")
        & (index.analysis_result_id == "totalsegmentator_ct_segmentations")
        & (index.Modality == "SR")
        & index.SeriesDescription.str.contains(" shape ", na=False)
        & index.PatientID.isin(people)
    ].reset_index(drop=True)
    print(f"{len(want):,} reports for {want.PatientID.nunique():,} people")

    parts = []
    for start in range(0, len(want), args.batch):
        parts.append(fetch_batch(want.iloc[start:start + args.batch], args.workers))
        print(f"{min(start + args.batch, len(want)):,} / {len(want):,}", flush=True)
    shapes = pd.concat(parts, ignore_index=True)
    info = want.rename(columns={"crdc_series_uuid": "series", "PatientID": "person",
                                "StudyInstanceUID": "study", "StudyDate": "date",
                                "SeriesDescription": "source"})
    info["source_series_number"] = info.source.str.extract(r"series (\d+)$", expand=False)
    out = info[["series", "person", "study", "date", "source_series_number"]].merge(shapes, on="series", how="inner")
    num = out.select_dtypes("float").columns
    out[num] = out[num].astype("float32")
    out.to_parquet(args.out, index=False)
    print(f"wrote {args.out}: {out.shape[0]:,} scans, {out.shape[1]} columns")


if __name__ == "__main__":
    main()
