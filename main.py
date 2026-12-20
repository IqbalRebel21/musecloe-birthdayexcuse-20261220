import os

LINE = (
    "I remembered, panicked, Venmo'd $50 to a stranger with your name, "
    "they replied 'love you too,' and now someone in Ohio thinks we're "
    "dating while you got nothing."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
