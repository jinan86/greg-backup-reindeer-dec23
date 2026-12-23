#!/usr/bin/env python3
"""Write the name of Santa's backup reindeer to entry.txt.

The joke is the anti-Rudolph: no glowing nose, no magic at all, just
a reindeer named Greg with a headlamp, a thermos, and two centuries
of perfect attendance. The plainest name on the roster is the whole
punchline, so the line stays short and lands in one breath.
"""

import os
from pathlib import Path

ENTRY = (
    "Meet Greg, Santa's backup reindeer: no glowing nose, no magic "
    "— just a headlamp, a thermos, and 200 years of perfect attendance."
)


def validate(text: str) -> str:
    """Return text if it passes every gate and craft check, else raise."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing space")
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1-160 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if not text.isprintable():
        raise ValueError("entry must be printable text")
    if not text.startswith("Meet Greg, Santa's backup reindeer:"):
        raise ValueError("entry must name Santa's backup reindeer up front")
    if not text.endswith("200 years of perfect attendance."):
        raise ValueError("entry must land on the perfect-attendance twist")
    for detail in ("no glowing nose", "no magic", "a headlamp",
                   "a thermos"):
        if detail not in text:
            raise ValueError(f"entry must keep the concrete detail: {detail}")
    if " — " not in text:
        raise ValueError("entry must keep the setup-then-pivot dash")
    if text.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    # The whole point is dodging the recycled names; keep them out.
    for cliche in ("Rudolph", "Blitzen", "Dasher", "Prancer", "red nose"):
        if cliche in text:
            raise ValueError(f"entry must not lean on the cliche: {cliche}")
    # The file is written as UTF-8; make sure it encodes cleanly.
    text.encode("utf-8")
    return text


def main() -> None:
    text = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
