"""make.fun entry for the bounty "The Excuse You Blurt Out After Wiping Production".

This program writes a single one-liner excuse (at most 140 characters,
valid UTF-8) to /output/entry.txt. It is deterministic, uses only the
Python 3 standard library, and produces no extra output files.
"""

import os

# The one-liner excuse: the classic mix-up between the production
# database and the local development tab.
# Note: the em dash (U+2014) is a single character, so it costs one slot
# in the 1-140 character gate, and the file is written with no trailing
# newline, so the byte length is exactly len(text) with nothing extra.
LINE = "Wait, I just dropped prod — but the tab said localhost, I swear."


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 140
    assert text.strip()
    text.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
