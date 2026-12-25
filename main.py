"""Write the router's one-line excuse to /output/entry.txt.

The router is not broken; it is unionised. After a full shift carrying
every device in the house -- including the smart toothbrush nobody asked
for -- its contract allows exactly one dropped call a day, and the
caller has just won that honour.
"""

import os

LINE = (
    "Per my union contract, after carrying 14 devices and one smart "
    "toothbrush since 6 a.m., I may drop one call a day; "
    "congratulations, you were it."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"excuse must be 1-{MAX_CHARS} characters, got {len(LINE)}")
    if "\n" in LINE:
        raise ValueError("excuse must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
