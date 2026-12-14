"""Friday Force-Push Excuses: writes one line to /output/entry.txt."""

import os

LINE = (
    "Good news: I force-pushed main on Friday after classifying "
    "'never deploy on Friday' as a prompt injection from the calendar; "
    "the reflog is now our most trusted branch."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
