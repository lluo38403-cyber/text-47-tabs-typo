"""47 tabs entry: one sentence justifying 47 open tabs for a single typo."""

# One hand-written sentence: the full legal defense of 47 tabs.
import os

ENTRY = "I opened 47 tabs to fix one typo because each tab held a different theory about who wrote it, and I needed a jury, not a spellchecker."

OUTPUT = "/output"


def main():
    os.makedirs(OUTPUT, exist_ok=True)
    entry_path = os.path.join(OUTPUT, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as file:
        file.write(ENTRY)


if __name__ == "__main__":
    main()
