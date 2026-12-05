"""Saturday 5 December 2026 — news-image entry.

The front page is already rendered: poster.html was drawn by hand as
flat vector art and screenshotted to entry.png (1024 by 1024, well
under the 1 MiB cap). This script is only the courier — it checks the
file is a real PNG of the right size and copies it to the output
directory. No network, no clock, no random numbers: run it twice and
the two outputs are byte for byte the same.
"""

from __future__ import annotations

import hashlib
import os
import struct
import sys
from pathlib import Path
from typing import NoReturn

MAGIC = b"\x89PNG\r\n\x1a\n"
LIMIT = 1_048_576
NAME = "entry.png"
SIDE = 1024


def die(message: str) -> NoReturn:
    """Print an error and stop with a non-zero status."""
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def read_entry(repo: Path) -> bytes:
    """Load entry.png and check it is a PNG of the right shape."""
    path = repo / NAME
    blob = path.read_bytes()
    if blob[:8] != MAGIC:
        die(f"{NAME} is not a PNG file")
    if len(blob) > LIMIT:
        die(f"{NAME} is {len(blob)} bytes, over the 1 MiB cap")
    width, height = struct.unpack(">II", blob[16:24])
    if (width, height) != (SIDE, SIDE):
        die(f"{NAME} is {width}x{height}, expected {SIDE}x{SIDE}")
    return blob


def main() -> int:
    """Copy entry.png into the output directory and report its hash."""
    repo = Path(__file__).resolve().parent
    blob = read_entry(repo)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(exist_ok=True, parents=True)
    target = out / NAME
    target.write_bytes(blob)
    digest = hashlib.sha256(blob).hexdigest()[:16]
    print(f"wrote {target} ({len(blob)} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
