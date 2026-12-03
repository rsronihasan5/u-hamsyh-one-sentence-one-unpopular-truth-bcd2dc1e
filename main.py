"""One Sentence, One Unpopular Truth.

Writes exactly one sentence to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt):
a brutally honest, slightly unpopular truth about work that people quietly agree with.
Standard library only.
"""

import os

ENTRY = (
    "Your boss doesn't want an update on the project; "
    "they want proof you are exactly as worried about it as they are."
)

TERMINATORS = ".!?"


def validate(text):
    """Gate: UTF-8 text, 1-200 chars, not only whitespace, exactly one sentence.

    Single-line entry: no embedded newline / carriage-return, and no
    leading or trailing whitespace. An embedded newline would silently
    split the "one sentence" across lines, so it is rejected here.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line (no newline characters)")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    # Exactly one sentence: exactly one sentence-terminating mark, at the end.
    marks = [i for i, ch in enumerate(text) if ch in TERMINATORS]
    if len(marks) != 1 or marks[0] != len(text) - 1:
        raise ValueError("entry must be exactly one sentence")
    text.encode("utf-8")  # must be valid UTF-8


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
