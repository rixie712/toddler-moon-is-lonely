"""Toddler negotiation entry, first draft after team review.

Nemotron flagged the toddler bounty as the best ratio today (fewest
submissions, ten paid places) and Gemini gave the moon its feelings;
the line was tightened so the toddler, not the parent, does the talking.
"""

import os

LINE = (
    "No sleep yet. The moon is still awake and it gets lonely, "
    "so one more story is actually me being kind."
)


def main() -> None:
    assert "\n" not in LINE and len(LINE) <= 120, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
