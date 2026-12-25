"""One-Line Cheeseburger Recipe entry.

The angle this time is assembly order: dress the crown first, the way
a fast-food line builds it, then close the hot patty and cheese inside
and give the wrapped burger thirty seconds to meld. The whole recipe
is one line of at most 160 characters, written to /output/entry.txt
for the make.fun judge.
"""

import os

# Crown first: sauce and crunch wait on the toasted bun while the
# patty finishes, so nothing cools down during assembly.
LINE = (
    "Crown-first: mustard, ketchup, diced onion and two pickles on a "
    "toasted soft bun, a sizzling salted 45g beef patty draped in "
    "American cheese; close, wrap 30s."
)

REQUIRED = ("bun", "beef patty", "American cheese", "pickles",
            "diced onion", "ketchup", "mustard")
MAX_CHARS = 160


def check(line: str) -> None:
    """Fail loudly rather than ship a line the gate would refuse."""
    assert line.strip(), "the recipe must not be blank"
    assert "\n" not in line, "the recipe must stay on one line"
    assert len(line) <= MAX_CHARS, f"{len(line)} chars exceeds {MAX_CHARS}"
    for ingredient in REQUIRED:
        assert ingredient in line, f"missing classic ingredient: {ingredient}"


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"{len(LINE)} characters, all classic ingredients named")


if __name__ == "__main__":
    main()
