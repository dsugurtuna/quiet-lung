"""Put every lung on the same 4 mm grid, so that people can be compared.

The lungs are stretched to one common box (88 x 72 x 104 points). Tissue density
is written as (HU + 1000) / 1000. So 0 is air and 1 is water.
"""
import numpy as np
from scipy import ndimage as ndi

SHAPE = (88, 72, 104)
STEP_MM = 4.0
BOX_MM = np.array([[70, 280], [70, 215], [82, 334]], float)


def noise(volume, body, density, smooth, inner, from_middle):
    """Scanner noise at 2 mm: in soft tissue (HU) and in healthy lung (density)."""
    soft = (volume > 0) & (volume < 90) & body
    soft = ndi.binary_erosion(soft, iterations=2)
    step = (volume[:, :, 1:] - volume[:, :, :-1]) / 2**0.5
    pairs = soft[:, :, 1:] & soft[:, :, :-1]
    in_soft = 1.4826 * np.median(np.abs(step[pairs])) if pairs.sum() > 500 else np.nan

    healthy = inner & (smooth < 0.27) & (from_middle > 28)
    step = (density[:, :, 1:] - density[:, :, :-1]) / 2**0.5
    pairs = healthy[:, :, 1:] & healthy[:, :, :-1]
    in_lung = 1.4826 * np.median(np.abs(step[pairs])) if pairs.sum() > 500 else np.nan
    return float(in_soft), float(in_lung)


def to_grid(found):
    """Take the output of find_lungs and return the lung on the common grid."""
    lung = found["lung"]
    density = np.clip((found["hu"] + 1000) / 1000, 0, 1.1).astype(np.float32)
    # A 10 mm median hides small vessels. Outside the lung we fill in 0.15.
    median = ndi.median_filter(np.where(lung, density, 0.15).astype(np.float32), size=5)
    blurred = ndi.gaussian_filter(np.where(lung, density, 0).astype(np.float32), 1.5)
    blurred /= np.maximum(ndi.gaussian_filter(lung.astype(np.float32), 1.5), 0.05)

    slices = np.where(lung.sum((1, 2)) > 100)[0]
    _, rows, columns = np.where(lung)
    edges = np.array(
        [
            [slices[0], slices[-1]],
            [np.percentile(rows, 1), np.percentile(rows, 99)],
            [np.percentile(columns, 1), np.percentile(columns, 99)],
        ],
        float,
    ) * 2
    scale = (edges[:, 1] - edges[:, 0]) / (BOX_MM[:, 1] - BOX_MM[:, 0])
    matrix = np.diag(scale * STEP_MM / 2)
    offset = (edges[:, 0] - scale * BOX_MM[:, 0]) / 2

    def move(image, outside=0):
        return ndi.affine_transform(
            image.astype(np.float32), matrix, offset, output_shape=SHAPE, order=1, cval=outside
        )

    in_soft, in_lung = noise(
        found["volume"], found["body"], density, median, found["inner"], found["from_middle"]
    )
    grid = dict(
        scale=scale,
        lung=move(lung) > 0.5,
        inner=move(found["inner"]) > 0.5,
        noise_soft=in_soft,
        noise_lung=in_lung,
    )
    images = dict(
        density=density,
        median=median,
        blurred=blurred,
        depth=found["depth"],
        from_middle=found["from_middle"],
    )
    for name, image in images.items():
        moved = move(image, 99 if name == "from_middle" else 0)
        # The locked exams kept these images in half precision. Keep the same rounding.
        grid[name] = np.clip(moved, -1, 99).astype(np.float16).astype(np.float32)
    return grid
