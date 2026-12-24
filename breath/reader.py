"""Read the change in breath between two scans from the shape of the heart.

The heart sits on the diaphragm. When you breathe in deeply the diaphragm goes
down. The heart gets longer and thinner. So the heart knows how deep the breath
was, and it can tell you without looking at the lung.
"""
import json
from pathlib import Path

import numpy as np

from .shapes import INPUTS, WITH_SIZE

WEIGHTS = Path(__file__).with_name("weights.json")
LIMIT = 5.0


def as_inputs(table):
    """Shape numbers as a matrix. Sizes go in as logarithms."""
    x = np.array(table[INPUTS], float)
    sized = np.array([name.split("|")[1] in WITH_SIZE for name in INPUTS])
    x[:, sized] = np.log(np.maximum(x[:, sized], 1e-6))
    return x


def as_change(first, second, scale):
    """Change of each shape number, in steps of its usual change between two scans."""
    change = (second - first) / scale
    return np.nan_to_num(np.clip(change, -LIMIT, LIMIT))


def load_weights(path=WEIGHTS):
    saved = json.loads(Path(path).read_text())
    if saved["inputs"] != INPUTS:
        raise ValueError("the weights were learned on other inputs")
    return np.array(saved["scale"]), np.array(saved["weights"])


def read_change(first, second):
    """Heart reading of the lung volume change, as a logarithm. 0 means no change.

    Give two tables with the columns in INPUTS. Swap them and the sign flips.
    """
    scale, weights = load_weights()
    return as_change(as_inputs(first), as_inputs(second), scale) @ weights


def percent(log_change):
    return 100 * (np.exp(log_change) - 1)
