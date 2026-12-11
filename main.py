#!/usr/bin/env python3
"""The Moon's review of Earth, after four billion years of watching.

Writes one line (at most 140 characters) to /output/entry.txt.
"""

import os

LINE = (
    "Four billion years of pulling your tides, and the best I can say is: "
    "beautiful place, terrible tenants, five stars anyway."
)

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # Gates: one line, 1-140 characters, a single sentence.
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE, "line must contain no newline"
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
    assert LINE.count(".") == 1 and LINE.endswith("."), (
        "line must be exactly one sentence ending with a period"
    )
    assert LINE == LINE.strip(), "line must have no leading/trailing whitespace"

    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
