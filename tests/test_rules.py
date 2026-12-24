"""The locked notes must stay as they were."""
import hashlib
from pathlib import Path

NOTES = Path(__file__).parent.parent / "rules" / "turkish"


def test_nobody_touched_the_locked_notes():
    lines = (NOTES / "SHA256.txt").read_text().split("\n")
    pairs = [line.split() for line in lines if line]
    assert len(pairs) == 4
    for expected, name in pairs:
        assert hashlib.sha256((NOTES / name).read_bytes()).hexdigest() == expected
