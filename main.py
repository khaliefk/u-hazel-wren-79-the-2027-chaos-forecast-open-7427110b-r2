#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open (resubmit): write one forecast line.

Stdlib only, deterministic: the same line on every run. Writes to
/output/entry.txt, falling back to ./entry.txt when /output is unavailable.
The line must be 1 to 140 characters of UTF-8 text, not only white space.
"""

from pathlib import Path

LINE = (
    "2027: owing $61,000 on his truck, he puts in $11 of gas, pats the "
    "pump, and says, 'Sorry, that's all I can do for you today.'"
)


def main() -> None:
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        raise ValueError("forecast line must be 1 to 140 characters")
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
