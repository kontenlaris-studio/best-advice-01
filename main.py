"""The Best Advice I Ever Got — make.fun one-liner entry.

One sentence (<=200 chars) of advice someone actually gave:
my grandfather, who lost money in every market since 1974, on
what never to invest in. The advice is earned by the source's
own failures and stays alive through the goat test: if you cannot
explain it to a goat, you do not understand it yourself.
"""

import os

ENTRY = (
    "My grandfather, who lost money in every market since 1974, told me: "
    "never invest in anything you can't explain to a goat."
)

# Brief: one sentence, no longer than 200 characters.
assert ENTRY.count(".") == 1, "entry must be a single sentence"
assert len(ENTRY) <= 200, f"entry too long: {len(ENTRY)} chars"


def main() -> None:
    print(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
