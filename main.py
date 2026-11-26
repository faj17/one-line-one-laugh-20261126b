"""One Line, One Laugh — make.fun entry.

Writes a single funny line to /output/entry.txt.
"""

SETUP = "I told my GPS I wanted to go home."
PUNCH = "It sighed and said, 'Buddy, so do I.'"


def assemble():
    """One breath: the setup states the wish, the punch gives the GPS a sigh of its own."""
    return SETUP + " " + PUNCH


LINE = assemble()


def validate(text):
    """The gate: 1-140 chars of UTF-8 text, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")


def main():
    validate(LINE)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
