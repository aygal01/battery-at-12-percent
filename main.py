#!/usr/bin/env python3
"""Print one funny one-line excuse for a phone at 12% battery.

Deterministic and stdlib-only: no randomness, network, clock,
or file access. The same line is printed on every run.
"""

EXCUSE = (
    "At 12% battery, I can answer one text, open Maps once, "
    "or die mid-sentence — so please choose my final act wisely."
)


def validate(line: str) -> str:
    """Return the line if it is a single, punchy, non-empty line."""
    if not line or line.strip() != line:
        raise ValueError("excuse must be non-empty with no outer padding")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be exactly one line")
    if len(line) > 160:
        raise ValueError("excuse must stay under 160 characters")
    if "12%" not in line:
        raise ValueError("excuse must mention the 12% battery")
    if "  " in line:
        raise ValueError("excuse must not contain double spaces")
    if line[-1] not in ".!?":
        raise ValueError("excuse must end with terminal punctuation")
    return line


def main() -> None:
    print(validate(EXCUSE))


if __name__ == "__main__":
    main()
