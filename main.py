"""The Dinner Table Argument Line — v2 entry for @wantorieta15 (account 2).

Reviser rewrite: the entry line is produced by a small stage pipeline
instead of module-level fragment constants. Labelled pieces are folded
together in order, then the finished line is checked against its pinned
length and sha256 before being written to entry.txt.

Pure standard library. No network, no secrets, no input files.
The output path follows MAKEFUN_OUTPUT_DIR with a /output fallback.
"""

import hashlib
import os
from functools import reduce

# Pinned identity of the entry: 122 characters, sha256 of the exact bytes.
PINNED_LENGTH = 122
PINNED_SHA256 = (
    "49d89f405051f100dc25adc831a247ced72f0221d6c2f2fc386c5373bceb08a1"
)

# The entry line, split into labelled pieces. The pipeline below folds
# these pieces together in order; the text itself is unchanged.
PIECES = [
    ("setup", "I'm convinced whoever says 'I'm not hungry' "),
    ("twist", "then eats half my fries is running a heist, "),
    ("punchline", "and the napkin is the getaway car."),
]


def _append_piece(accumulated, piece):
    """Fold one labelled piece onto the line built so far."""
    label, text = piece
    if not label or not text:
        raise ValueError("empty pipeline piece")
    return accumulated + text


def build_line(pieces=PIECES):
    """Fold the labelled pieces into the single entry sentence."""
    return reduce(_append_piece, pieces, "")


def _checks(line):
    """Yield (ok, message) pairs for every rule the entry must pass."""
    yield (len(line) == PINNED_LENGTH,
           "entry length %d, expected %d" % (len(line), PINNED_LENGTH))
    yield (1 <= len(line) <= 180, "entry must be 1-180 characters")
    yield ("\n" not in line and "\r" not in line, "entry must be one line")
    yield (line.count(".") == 1 and line.endswith("."),
           "entry must be a single sentence")
    digest = hashlib.sha256(line.encode("utf-8")).hexdigest()
    yield (digest == PINNED_SHA256, "entry sha256 mismatch: %s" % digest)


def validate_line(line):
    """Fail loudly unless every check on the assembled line passes."""
    for ok, message in _checks(line):
        if not ok:
            raise ValueError(message)


def output_dir():
    """Output directory: MAKEFUN_OUTPUT_DIR, falling back to /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def save_line(line, directory):
    """Write the line straight to entry.txt: plain open() + chmod 0644.

    No temporary file and no atomic rename, so the output keeps normal
    readable permissions for the grader.
    """
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(target, 0o644)
    return target


def main():
    line = build_line()
    validate_line(line)
    save_line(line, output_dir())


if __name__ == "__main__":
    main()
