"""Find the lungs in a small chest CT (2 mm voxels, HU, head up, back at the end of y).

Air is anything below -400 HU inside the body. The windpipe comes out. Then the
right and the left lung are closed one by one. If you close both together, the
heart can end up inside "lung" where the two lungs touch in front.
"""
import numpy as np
from scipy import ndimage as ndi

VOXEL_MM = 2.0
VOXEL_ML = 0.008
FACES = ndi.generate_binary_structure(3, 1)
CROSS = ndi.generate_binary_structure(2, 1)
IN_SLICE = np.ones((1, 3, 3))


def find_body(volume):
    """The largest soft object. Each slice is closed and filled."""
    soft = ndi.binary_opening(volume > -300, structure=IN_SLICE, iterations=2)
    labels, count = ndi.label(soft)
    if count == 0:
        raise ValueError("no body found in this scan")
    sizes = np.bincount(labels.ravel())
    sizes[0] = 0
    largest = labels == sizes.argmax()
    slices = []
    for s in largest:
        closed = ndi.binary_closing(np.pad(s, 6), iterations=3)
        slices.append(ndi.binary_fill_holes(closed[6:-6, 6:-6]))
    return np.stack(slices)


def find_air(volume, body):
    """Air inside the body. Only pieces over 0.12 litres count."""
    inside = ndi.binary_erosion(body, structure=IN_SLICE, iterations=2)
    air = ndi.binary_opening((volume < -400) & inside)
    labels, _ = ndi.label(air)
    sizes = np.bincount(labels.ravel())
    sizes[0] = 0
    return np.isin(labels, np.where(sizes * VOXEL_ML / 1000 > 0.12)[0])


def _midline(air):
    """Middle of the chest in each slice: halfway between the outer lung edges."""
    middle = np.full(len(air), np.nan)
    for i, s in enumerate(air):
        columns = np.where(s.sum(0) > 2)[0]
        if len(columns) > 40:
            middle[i] = (columns[0] + columns[-1]) / 2
    known = np.isfinite(middle)
    if known.sum() <= 5:
        return np.full(len(air), air.shape[2] / 2.0)
    smooth = ndi.median_filter(middle[known], 15)
    return np.interp(np.arange(len(air)), np.where(known)[0], smooth)


def _windpipe_and_sides(air, middle):
    """Mark the windpipe, and say which side (1 right, 2 left) each column is on."""
    nz, _, nx = air.shape
    rows = np.where(air.any((0, 2)))[0]
    middle_row = (rows[0] + rows[-1]) / 2
    pipe = np.zeros_like(air)
    side = np.zeros_like(air, np.int8)
    for i in range(nz):
        s = air[i]
        if not s.any():
            continue
        labels, count = ndi.label(s, structure=CROSS)
        if count > 1:
            area = np.bincount(labels.ravel()) * 4.0
            area[0] = 0
            centres = ndi.center_of_mass(s, labels, range(1, count + 1))
            for j, (row, column) in enumerate(centres, 1):
                near_middle = abs(column - middle[i]) * 2 < 34 and abs(row - middle_row) * 2 < 60
                if area[j] < 1100 and near_middle:
                    pipe[i] |= labels == j
        # Cut where there is the least air close to the midline.
        per_column = (s & ~pipe[i]).sum(0).astype(float)
        low = int(max(2, middle[i] - 22))
        high = int(min(nx - 3, middle[i] + 22))
        cost = ndi.uniform_filter1d(per_column, 3)[low:high]
        cost = cost + 0.02 * np.abs(np.arange(low, high) - middle[i])
        cut = low + int(cost.argmin())
        side[i, :, :cut] = 1
        side[i, :, cut:] = 2
    return pipe, side


def _between_the_lungs(lungs):
    """Everything between the two lungs, row by row: heart, vessels, windpipe."""
    nz, _, nx = lungs.shape
    between = np.zeros(lungs.shape, bool)
    columns = np.arange(nx)[None]
    for i in range(nz):
        right, left = lungs[i] == 1, lungs[i] == 2
        right_edge = np.where(right.any(1), nx - 1 - right[:, ::-1].argmax(1), -1)
        left_edge = np.where(left.any(1), left.argmax(1), nx + 1)
        gap = (right_edge >= 0) & (left_edge <= nx) & (left_edge - right_edge > 1)
        between[i] = gap[:, None] & (columns > right_edge[:, None]) & (columns < left_edge[:, None])
    return between


def find_lungs(volume):
    """Return a dict with the lungs and two distances, cropped to the chest.

    lung        True inside the lungs
    inner       lung more than 4 mm deep and more than 14 mm from the middle
    depth       mm from the lung surface
    from_middle mm from the middle of the chest (heart, windpipe, big vessels)
    """
    volume = volume.astype(np.float32)
    body = find_body(volume)
    air = find_air(volume, body)
    if air.sum() < 2e4:
        raise ValueError("no lungs found in this scan")

    corner, box = [], []
    for axes in ((1, 2), (0, 2), (0, 1)):
        used = np.where(air.any(axes))[0]
        start = max(0, used[0] - 10)
        corner.append(start)
        box.append(slice(start, used[-1] + 11))
    box = tuple(box)
    cropped, body_box, air = volume[box], body[box], air[box].copy()

    middle = _midline(air)
    pipe, side = _windpipe_and_sides(air, middle)
    air &= ~pipe

    lungs = np.zeros(air.shape, np.int8)
    for one in (1, 2):
        part = np.pad(air & (side == one), 9)
        part = ndi.binary_closing(part, structure=FACES, iterations=7)[9:-9, 9:-9, 9:-9]
        part = np.stack([ndi.binary_fill_holes(s) for s in part & body_box])
        lungs[part & (lungs == 0)] = one
    pipe = ndi.binary_dilation(pipe, structure=FACES, iterations=2)
    lungs[pipe] = 0

    between = _between_the_lungs(lungs) | pipe
    lung = lungs > 0
    if between.any():
        from_middle = ndi.distance_transform_edt(~between) * VOXEL_MM
    else:
        from_middle = np.full(lung.shape, 99.0)
    depth = ndi.distance_transform_edt(np.pad(lung, 1))[1:-1, 1:-1, 1:-1] * VOXEL_MM
    return dict(
        hu=cropped,
        lung=lung,
        inner=lung & (depth > 4) & (from_middle > 14),
        depth=depth,
        from_middle=from_middle,
        body=body,
        volume=volume,
        corner=np.array(corner),
    )
