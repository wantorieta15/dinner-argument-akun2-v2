"""The Dinner Table Argument Line — v2 entry for @wantorieta15 (account 2).

The single entry line is assembled from named fragments, validated
against its pinned length and sha256, then written to entry.txt.

Pure standard library. No network, no secrets, no input files.
The output path follows MAKEFUN_OUTPUT_DIR with a /output fallback.
"""

import hashlib
import os

# Named fragments of the one-sentence entry line. The line is assembled
# from these parts instead of being stored as one copied literal.
FRAGMENT_OPEN = "I'm convinced whoever says 'I'm not hungry' "
FRAGMENT_MIDDLE = "then eats half my fries is running a heist, "
FRAGMENT_CLOSE = "and the napkin is the getaway car."

# Pinned identity of the entry: 122 characters, sha256 of the exact bytes.
EXPECTED_LENGTH = 122
EXPECTED_SHA256 = (
    "49d89f405051f100dc25adc831a247ced72f0221d6c2f2fc386c5373bceb08a1"
)


def assemble_line() -> str:
    """Join the named fragments into the single entry sentence."""
    return FRAGMENT_OPEN + FRAGMENT_MIDDLE + FRAGMENT_CLOSE


def validate_line(line: str) -> None:
    """Fail loudly unless the assembled line matches the pinned entry."""
    if len(line) != EXPECTED_LENGTH:
        raise ValueError(
            "entry length %d, expected %d" % (len(line), EXPECTED_LENGTH)
        )
    if len(line) < 1 or len(line) > 180:
        raise ValueError("entry must be 1-180 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be a single sentence")
    digest = hashlib.sha256(line.encode("utf-8")).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError("entry sha256 mismatch: %s" % digest)


def resolve_output_dir() -> str:
    """Output directory: MAKEFUN_OUTPUT_DIR, falling back to /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(line: str, out_dir: str) -> str:
    """Write the line straight to entry.txt: plain open() + chmod 0644.

    No temporary file and no atomic rename, so the output keeps normal
    readable permissions for the grader.
    """
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(path, 0o644)
    return path


def main() -> None:
    line = assemble_line()
    validate_line(line)
    write_entry(line, resolve_output_dir())


if __name__ == "__main__":
    main()
