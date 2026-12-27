"""Smoke detector restaurant review: one scathing line, written to /output/entry.txt."""

import os
from pathlib import Path

# Winner of 10 candidates: menu structure, the tea-towel image every home
# knows, and the detector reviewing like a critic who had to scream.
REVIEW = (
    "A bold tasting menu: smoke for the starter, smoke for the main, and "
    "for dessert, the chef waving a tea towel at me."
)


def main() -> None:
    assert 1 <= len(REVIEW) <= 180
    dest = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    try:
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(REVIEW + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(REVIEW + "\n", encoding="utf-8")
    print(REVIEW)


if __name__ == "__main__":
    main()
