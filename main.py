"""Write a one-line excuse for forgetting a birthday."""

import os

ENTRY = (
    "I saved your birthday as my password, forgot it, "
    "so now even my bank thinks I'm a stranger."
)


def validate(entry: str) -> str:
    """Enforce the competition gate: one non-empty line, at most 200 chars."""
    cleaned = entry.strip()
    if not cleaned:
        raise ValueError("entry must not be empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be exactly one line")
    if len(cleaned) > 200:
        raise ValueError("entry must be at most 200 characters")
    return cleaned


def main() -> None:
    entry = validate(ENTRY)
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")


if __name__ == "__main__":
    main()
