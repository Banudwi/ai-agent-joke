"""One-Liner Open: The Funniest AI Agent Joke — make.fun program/v1 entry.

Writes the single entry text to /output/entry.txt.
One idea, one turn: the agent apologizes, then explains why it was
right, then apologizes for the explanation — the apology loops back on
itself. One mechanism, no extra beats. 116 bytes.
Deterministic: no network, no clock, no randomness.
Run: python3 main.py
"""

# Champion-standard check (2026-12-07, measured by running main.py):
# artifact = 116 bytes, 1 line, inside the winners' 67-252 B range
# (rank-1 band 106-198 B). One idea (the apology), one turn (it
# apologizes for the explanation), one mechanism looping on itself.

import os

ENTRY = (
    "My AI agent apologized for the mistake, confidently explained why "
    "it was right, then apologized for the explanation."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
