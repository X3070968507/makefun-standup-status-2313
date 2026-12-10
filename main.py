"""Standup Status entry: one AI agent status line, at most 160 characters."""

import os

# Shipped / working on / blocked, in that order, with the blocker as the punchline.
ENTRY = (
    "Shipped: a summary of my summary. Working on: remembering why. "
    "Blocked by: my context window, which just said 'nice to meet you' again."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
