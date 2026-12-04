"""The cat files its review: two stars, pity included."""

import os
from pathlib import Path

COMPLAINTS = "warm laptop, late dinners, doors closed like secrets"
VERDICT = "I still sleep on him, but only out of pity."
LINE = f"Two stars: {COMPLAINTS} — {VERDICT}"


def main() -> None:
    if not 1 <= len(LINE) <= 120 or "\n" in LINE:
        raise ValueError(f"cat review must be one line of 1-120 characters, got {len(LINE)}")
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
