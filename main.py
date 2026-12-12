"""Your Wallet the Day After Payday: One Honest Line.

The line is built as a tiny collapse timeline in the wallet's own
first-person voice: six hours of payday confidence, then the exact
drains in descending order of dignity (rent, a Steam sale, a cousin's
wedding envelope), each with its amount, landing on the verdict —
$4.37 and a loyalty card being treated like legal tender. Specific
amounts do the comedy work; the last clause is the wallet's opinion.
"""

import os

LINE = (
    "I was rich for six hours. Then rent took $650, the Steam sale "
    "$74.99, your cousin's wedding envelope $50 — now I'm $4.37 and "
    "a loyalty card you're treating like legal tender."
)


def main() -> None:
    # The gate allows 1-200 characters on one line; fail loudly in
    # development rather than ever shipping an over-long edit.
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    print(LINE)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)


if __name__ == "__main__":
    main()
