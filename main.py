#!/usr/bin/env python3
"""Write a reusable image prompt that forces one concrete visual detail.

The prompt is a swap-only template: replace [subject] with anything and
the after-rain light, wet pavement, 35mm eye-level framing and the one
wet leaf stuck to the subject still hold, so the picture stays believable.
Line two names that forced detail plainly. The whole text is 135 of the
140 characters the gate allows, in exactly two lines.
"""

import os
from pathlib import Path

ENTRY = (
    "[subject] outdoors after rain, low sun from left, wet pavement, "
    "35mm eye-level photo, one wet leaf stuck to it\n"
    "one wet leaf stuck to it"
)


def main() -> None:
    raw = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    out_dir = Path(raw).expanduser() if raw else Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
