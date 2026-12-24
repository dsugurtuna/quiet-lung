"""Checks of the score on made-up chests, where I know the answer."""
import numpy as np
import pydicom
import pytest
import SimpleITK as sitk
from made_up_chest import LUNG_ML, chest, lungs

from patchiness import find_lungs, measure, quarter
from patchiness.read_scan import read_scan


@pytest.fixture(scope="module")
def patchy():
    return measure(chest(patches=20))


def test_finds_both_lungs():
    found = find_lungs(chest())
    assert found["lung"].sum() * 0.008 == pytest.approx(LUNG_ML, rel=0.02)


def test_even_lung_scores_close_to_zero():
    assert measure(chest())["patchiness"] < 0.002


def test_patchier_lung_scores_higher(patchy):
    a_bit = measure(chest(patches=10))["patchiness"]
    a_lot = measure(chest(patches=40))["patchiness"]
    assert a_bit < patchy["patchiness"] < a_lot


def test_dense_back_is_not_patchiness(patchy):
    """Everybody's lung is denser at the back. That must not count."""
    assert measure(chest(tilt=80))["patchiness"] < 0.002
    tilted = measure(chest(patches=20, tilt=80))["patchiness"]
    assert tilted == pytest.approx(patchy["patchiness"], rel=0.02)


def test_a_spot_does_not_change_the_score(patchy):
    """The score comes from tissue far from the sick part."""
    spot = measure(chest(patches=20, spot=True))
    assert spot["dense30_ml"] == pytest.approx(33.5, rel=0.1)
    assert spot["healthy_ml"] < patchy["healthy_ml"] - 100
    assert spot["patchiness"] == pytest.approx(patchy["patchiness"], rel=0.03)


def test_no_score_when_too_little_is_left():
    assert measure(chest(patches=20, sick=True))["patchiness"] is None


def test_quarters():
    assert [quarter(s) for s in (0.010, 0.012, 0.015, 0.020)] == [1, 2, 3, 4]


def test_lungs_are_on_the_right_side():
    right, left = lungs()
    volume = chest()
    volume[left] += 60  # the left lung is denser
    found = find_lungs(volume)
    half = found["hu"].shape[2] // 2
    inside = found["lung"]
    right_mean = found["hu"][:, :, :half][inside[:, :, :half]].mean()
    left_mean = found["hu"][:, :, half:][inside[:, :, half:]].mean()
    assert left_mean - right_mean == pytest.approx(60, abs=5)


def save_dicom(volume, folder):
    """Write a 2 mm volume as a plain DICOM series. File names go against the order."""
    series = pydicom.uid.generate_uid()
    for i, picture in enumerate(volume):
        s = pydicom.dataset.Dataset()
        s.file_meta = pydicom.dataset.FileMetaDataset()
        s.file_meta.TransferSyntaxUID = pydicom.uid.ExplicitVRLittleEndian
        s.file_meta.MediaStorageSOPClassUID = pydicom.uid.CTImageStorage
        s.file_meta.MediaStorageSOPInstanceUID = pydicom.uid.generate_uid()
        s.SOPClassUID = s.file_meta.MediaStorageSOPClassUID
        s.SOPInstanceUID = s.file_meta.MediaStorageSOPInstanceUID
        s.SeriesInstanceUID = series
        s.Modality = "CT"
        s.Rows, s.Columns = picture.shape
        s.PixelSpacing = [2, 2]
        s.ImagePositionPatient = [0, 0, 2 * i]
        s.ImageOrientationPatient = [1, 0, 0, 0, 1, 0]
        s.RescaleSlope, s.RescaleIntercept = 1, -1024
        s.SamplesPerPixel, s.PhotometricInterpretation = 1, "MONOCHROME2"
        s.BitsAllocated, s.BitsStored, s.HighBit, s.PixelRepresentation = 16, 16, 15, 0
        s.PixelData = np.round(picture + 1024).clip(0, 4000).astype(np.uint16).tobytes()
        s.save_as(folder / f"{len(volume) - i:04d}.dcm", enforce_file_format=True)


def test_same_scan_same_score_from_every_kind_of_file(tmp_path, patchy):
    volume = chest(patches=20)
    dicom = tmp_path / "dicom"
    dicom.mkdir()
    save_dicom(volume, dicom)

    image = sitk.GetImageFromArray(np.round(volume).astype(np.int16))
    image.SetSpacing((2, 2, 2))
    sitk.WriteImage(image, str(tmp_path / "scan.mha"))
    # The same scan, stored from the head down and from the left to the right.
    turned = sitk.DICOMOrient(image, "RAI")
    sitk.WriteImage(turned, str(tmp_path / "turned.nii.gz"))

    for path in (dicom, tmp_path / "scan.mha", tmp_path / "turned.nii.gz"):
        read, step = read_scan(path)
        numbers = measure(read)
        assert step == pytest.approx(2)
        assert numbers["patchiness"] == pytest.approx(patchy["patchiness"], rel=0.01)
        assert numbers["left"] == pytest.approx(patchy["left"], rel=0.01)


def test_half_a_scan_is_refused(tmp_path):
    save_dicom(chest()[:60], tmp_path)
    with pytest.raises(ValueError, match="too short"):
        read_scan(tmp_path)
