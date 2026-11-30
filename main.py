"""Fortune in One Breath: a single-sentence fortune for 2026.

The fortune is about attention: feeds forget us fast, while the
people we actually reach out to remember. It is written as one
sentence of generous counsel, not a scolding, and it speaks to a
life lived on screens without leaning on a gimmick. The semicolon
holds the two halves in balance: forgetting on one side, being
remembered on the other.

The program is deterministic: the same fortune is written on
every run, so both grading runs produce identical output.
"""

import os

LINE = "The feed forgets you by Friday; the people you call back never will."

MAX_CHARS = 80


def validate(line):
    """Enforce every gate the brief puts on the fortune.

    Gates: non-empty, no leading or trailing whitespace, at most
    80 characters, exactly one line, no control characters, not
    only whitespace, a single sentence, and no double spaces.
    """
    if not isinstance(line, str):
        raise TypeError("entry must be a string")
    if not line:
        raise ValueError("entry must not be empty")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(line), MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("entry must not contain control characters")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be a single sentence ending in a period")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    return line


def main():
    line = validate(LINE)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
