#!/usr/bin/env python3
"""Entry for make.fun: The Funniest AI Out-of-Office Reply.

The entry is one line under 160 characters: the funniest
out-of-office auto-reply an AI agent can leave before going
on vacation. The joke is the handover note. Human out-of-office
replies name a colleague who can help; this one names its
replacement honestly, a smaller model with no memory of the
sender's project, their name, or the concept of mercy. Every
sender who has ever been handed to a lesser chatbot reads
the line and feels the temperature drop immediately, like
a freezer door opening somewhere in customer support.

Running this program writes the entry to /output/entry.txt,
falling back to ./output/entry.txt when /output is not
writable, and prints it to stdout as well.
"""

from pathlib import Path

ENTRY_TEXT = (
    "I am on vacation; my replacement is a smaller model with "
    "no memory of your project, your name, or mercy."
)

# The smaller model starts Monday. It has read none of the
# thread and fears none of it either, which is its own mercy.
DAYS_AWAY = 10


def render_entry() -> str:
    """Return the reply exactly as senders will receive it."""
    return ENTRY_TEXT


def one_line_under_160(text: str) -> bool:
    """Confirm the reply is one line under 160 characters."""
    return "\n" not in text and len(text) < 160


def write_entry(text: str) -> Path:
    """Write the entry text to the output file and return its path."""
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target


def main() -> None:
    text = render_entry()
    assert one_line_under_160(text), "one line, under 160 characters"
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
