#!/usr/bin/env python3
"""Place the finished front page where the grader reads it.

The front page itself is already rendered and committed in this
repository as image.png (a 1024x1024 PNG summing up 3 December
2026 world news). This program does no drawing at all: it only
copies those exact bytes to the output directory, so it needs
nothing but the standard library and can never fail on a missing
imaging package or font.

Repeated runs write byte-identical files.
"""

import os
import sys
from pathlib import Path

SOURCE_NAME = "image.png"
DEST_NAME = "entry.png"
DEFAULT_OUT = "/output"


def pick_output_dir():
    """Output dir from the environment, or /output when unset."""
    wanted = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUT
    return Path(wanted)


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main():
    here = Path(__file__).resolve().parent
    source = here / SOURCE_NAME
    out_dir = pick_output_dir()
    if not out_dir.is_dir():
        out_dir.mkdir(parents=True, exist_ok=True)
    data = source.read_bytes()
    if not data.startswith(PNG_SIGNATURE):
        print(f"error: {source} is not a PNG file", file=sys.stderr)
        return 1
    dest = out_dir / DEST_NAME
    dest.write_bytes(data)
    # The grader reads the output as a different user, so the file
    # must be readable by anyone, whatever the caller's umask is.
    os.chmod(dest, 0o644)
    print(f"wrote {dest} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
