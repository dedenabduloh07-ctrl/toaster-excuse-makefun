"""The toaster explains itself, in first person.

Draft: one concrete grudge (frozen bread, dial at 6, owner walks
away) and the punchline saved for the back half of the line.
No title, no wrapping quotes, one line only.
"""

import os

LINE = (
    "You forced frozen sourdough into me, cranked me to 6, and went to "
    "shower, so yes, I burned it — I toast bread, I don't supervise it."
)

LIMIT = 160


def main():
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
