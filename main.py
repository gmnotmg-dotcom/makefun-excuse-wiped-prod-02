#!/usr/bin/env python3
"""make.fun entry: The Excuse You Blurt Out After Wiping Production.

Writes one line (<=140 chars, valid UTF-8) to /output/entry.txt.
Deterministic, standard library only. No trailing newline: the gate
counts characters, so the file holds exactly the spoken line.
"""

import os

LINE = "Wait, I just dropped prod \u2014 but the tab said localhost, I swear."


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 140, "line must be 1-140 characters"
    assert text.strip(), "line must not be only whitespace"
    text.encode("utf-8")  # gate: valid UTF-8
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    # Print for local visibility only; the sandbox grade reads
    # /output/entry.txt, not stdout.
    print(text)


if __name__ == "__main__":
    main()
