# SPDX-License-Identifier: MIT
"""Write one funny line: the umbrella's excuse for vanishing in the rain."""

from pathlib import Path

LINE = (
    "I didn't vanish, I filed for divorce: you only touch me when it's wet, "
    "you lost my strap, and Tuesday you left me dripping in a taxi like a "
    "one-night stand."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 280 characters, one line only.
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
