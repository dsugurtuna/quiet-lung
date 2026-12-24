"""Read a chest CT and make it a small 2 mm volume.

Works with a folder of DICOM files, or one NIfTI or MetaImage file.
In the result z goes up to the head, y goes to the back and x goes to the
patient's left. Values are Hounsfield units.
"""
from pathlib import Path

import numpy as np

SCAN_FILES = (".nii", ".nii.gz", ".mha", ".mhd")


def read_dicom(folder):
    """Read one CT series. Return the volume and its spacing in mm (z, y, x)."""
    import pydicom

    slices = []
    for path in sorted(Path(folder).iterdir()):
        if not path.is_file():
            continue
        s = pydicom.dcmread(path, force=True)
        if hasattr(s, "ImagePositionPatient") and "PixelData" in s:
            slices.append((float(s.ImagePositionPatient[2]), s))
    if len(slices) < 40:
        raise ValueError(f"found {len(slices)} CT slices in {folder}, need at least 40")
    if len({s.get("SeriesInstanceUID") for _, s in slices}) > 1:
        raise ValueError(f"{folder} holds more than one series, give one series only")

    slices.sort(key=lambda pair: pair[0])
    height = np.array([z for z, _ in slices])
    new = np.r_[True, np.diff(height) > 0.05]
    slices = [s for (_, s), keep in zip(slices, new) if keep]
    height = height[new]

    first = slices[0]
    direction = [float(x) for x in first.ImageOrientationPatient]
    if abs(abs(direction[0]) - 1) > 0.02 or abs(abs(direction[4]) - 1) > 0.02:
        raise ValueError("these are not plain axial slices")
    steps = np.diff(height)
    step = float(np.median(steps))
    if np.ptp(height) < 180:
        raise ValueError(f"the scan covers {np.ptp(height):.0f} mm, too short for a whole chest")
    if steps.max() / step > 2.5:
        raise ValueError("some slices are missing")

    volume = np.stack(
        [
            s.pixel_array.astype(np.float32) * float(getattr(s, "RescaleSlope", 1))
            + float(getattr(s, "RescaleIntercept", 0))
            for s in slices
        ]
    )
    if direction[0] < 0:
        volume = volume[:, :, ::-1]
    if direction[4] < 0:
        volume = volume[:, ::-1]
    across, along = float(first.PixelSpacing[0]), float(first.PixelSpacing[1])
    return volume, (step, across, along)


def read_file(path):
    """Read a NIfTI or MetaImage file and turn it to the same direction as DICOM."""
    import SimpleITK as sitk

    image = sitk.DICOMOrient(sitk.ReadImage(str(path)), "LPS")
    x, y, z = image.GetSpacing()
    return sitk.GetArrayFromImage(image).astype(np.float32), (z, y, x)


def shrink(volume, spacing):
    """Average down to 2 mm. Slices thicker than 1.4 mm are filled in between."""
    import cv2

    cv2.setNumThreads(1)
    volume = np.ascontiguousarray(np.clip(volume, -1024, 3000).astype(np.int16))
    step = spacing[0]
    ny = int(round(volume.shape[1] * spacing[1] / 2))
    nx = int(round(volume.shape[2] * spacing[2] / 2))
    small = np.stack([cv2.resize(s, (nx, ny), interpolation=cv2.INTER_AREA) for s in volume])
    small = small.astype(np.float32)
    count = max(1, int(len(volume) * step // 2))
    if step <= 1.4:
        edges = np.round(np.arange(count + 1) * 2 / step).astype(int)
        edges[-1] = min(edges[-1], len(volume))
        out = [small[a : max(a + 1, b)].mean(0) for a, b in zip(edges[:-1], edges[1:])]
        return np.stack(out).astype(np.int16)
    place = np.clip((np.arange(count) + 0.5) * 2 / step - 0.5, 0, len(volume) - 1)
    below = np.floor(place).astype(int)
    above = np.minimum(below + 1, len(volume) - 1)
    share = (place - below)[:, None, None]
    return (small[below] * (1 - share) + small[above] * share).astype(np.int16)


def read_scan(path):
    """Read any supported scan. Return the 2 mm volume and the slice step in mm."""
    path = Path(path)
    if path.is_dir():
        volume, spacing = read_dicom(path)
    elif path.name.lower().endswith(SCAN_FILES):
        volume, spacing = read_file(path)
    else:
        raise ValueError(f"cannot read {path.name}: give a DICOM folder, or a .nii, .nii.gz or .mha file")
    return shrink(volume, spacing), spacing[0]
