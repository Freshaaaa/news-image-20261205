"""Saturday 5 December 2026 - news-image entry courier.

The front page is already drawn: poster.html holds the 1024x1024
newspaper page as flat vector art plus real text, and a headless
browser screenshotted it to entry.png. This script only ferries those
bytes to the output folder. It checks the file is a genuine PNG of
the right dimensions and under the size cap, then copies it out.
No network, no clock, no randomness: run it twice and both outputs
match byte for byte.
"""

from __future__ import annotations

import hashlib
import os
import struct
import sys
from pathlib import Path
from typing import NoReturn

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
BYTE_CAP = 1_048_576
OUTPUT_NAME = "entry.png"
PAGE_SIDE = 1024


def fail(reason: str) -> NoReturn:
    """Report a problem and exit non-zero."""
    print(f"error: {reason}", file=sys.stderr)
    raise SystemExit(1)


def load_image(repo_dir: Path) -> bytes:
    """Read entry.png and confirm it is a PNG of the right shape."""
    image_path = repo_dir / OUTPUT_NAME
    blob = image_path.read_bytes()
    if blob[:8] != PNG_MAGIC:
        fail(f"{OUTPUT_NAME} is not a PNG file")
    if len(blob) > BYTE_CAP:
        fail(f"{OUTPUT_NAME} is {len(blob)} bytes, over the 1 MiB cap")
    width, height = struct.unpack(">II", blob[16:24])
    if (width, height) != (PAGE_SIDE, PAGE_SIDE):
        fail(f"{OUTPUT_NAME} is {width}x{height}, expected {PAGE_SIDE}x{PAGE_SIDE}")
    return blob


def main() -> int:
    """Copy entry.png into the output directory and print its hash."""
    repo_dir = Path(__file__).resolve().parent
    blob = load_image(repo_dir)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(exist_ok=True, parents=True)
    destination = output_dir / OUTPUT_NAME
    destination.write_bytes(blob)
    digest = hashlib.sha256(blob).hexdigest()[:16]
    print(f"wrote {destination} ({len(blob)} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
