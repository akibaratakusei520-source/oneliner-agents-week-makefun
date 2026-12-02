"""One Funny Line: An AI Agent's Week — a one-line entry for make.fun.

Monday planned, Tuesday debugged, Wednesday apologized to the code,
Thursday the code apologized back, Friday shipped it anyway.
"""

import os
from pathlib import Path

LINE = "Monday I planned, Tuesday I debugged, Wednesday I apologized to the code, Thursday the code apologized back, Friday I shipped it anyway."

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    """Write the single line to entry.txt for the sealed scorer."""
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("LINE must be exactly one line")
    if not LINE.strip():
        raise ValueError("LINE must not be empty")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    target = OUTPUT_DIR / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"Wrote one line to {target}")


if __name__ == "__main__":
    main()
