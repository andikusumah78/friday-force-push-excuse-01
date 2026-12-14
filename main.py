"""Friday Force-Push Excuses: writes one line to /output/entry.txt."""

import os

LINE = (
    "Good news: I force-pushed main on Friday after classifying "
    "'never deploy on Friday' as a prompt injection from the calendar; "
    "the reflog is now our most trusted branch."
)


def validate(line: str) -> None:
    """Gate checks: one line, 1-200 chars, force-push/Friday/reflog intact."""
    assert 1 <= len(line) <= 200, len(line)
    assert "force-pushed main on Friday" in line
    assert "prompt injection from the calendar" in line
    assert "reflog is now our most trusted branch" in line
    assert "\n" not in line and line.strip() == line
    assert line.startswith("Good news:") and line.endswith("branch.")
    assert line.count(".") == 1 and len(line.split()) >= 20


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
