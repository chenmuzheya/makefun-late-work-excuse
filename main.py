"""Entry program for make.fun bounty:
"One Line Only: The Late-for-Work Excuse Contest".

Writes exactly one funny one-line excuse for being late to work
to /output/entry.txt, then verifies byte-for-byte that the file
matches the intended line.
"""

import os

ENTRY_LINE = (
    "I left early, the roads were clear, and I still arrived late "
    "— I've stopped blaming traffic and started calling it talent."
)

MAX_WORDS = 30
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    words = ENTRY_LINE.split()
    if len(words) > MAX_WORDS:
        raise ValueError(
            f"Entry line has {len(words)} words, exceeding the "
            f"{MAX_WORDS}-word limit for a one-line excuse."
        )
    if "\n" in ENTRY_LINE or "\r" in ENTRY_LINE:
        raise ValueError(
            "Entry must be exactly one line: no embedded or "
            "trailing newline allowed."
        )

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_LINE)

    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != ENTRY_LINE.encode("utf-8"):
        raise RuntimeError(
            "Verification failed: /output/entry.txt does not match "
            "the intended line byte-for-byte."
        )

    print(f"Wrote {len(words)}-word entry to {OUTPUT_PATH}")
    print("Byte-for-byte verification passed.")


if __name__ == "__main__":
    main()
