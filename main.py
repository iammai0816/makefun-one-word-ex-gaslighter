"""One Word From Your Ex — entry word: Gaslighter.

The ex's verdict, in a single word: Gaslighter.

She would pick this one because every argument ended the same way — he
rewrote what was said, what was promised, what actually happened, until she
started doubting her own memory instead of his story. It is the most
painfully honest word she could use: not an insult, a diagnosis.

The program writes exactly that one word to /output/entry.txt.
"""

import os

WORD = "Gaslighter"


def main() -> None:
    """Write the single entry word to entry.txt under the output dir."""
    # Gate: the entry must be exactly one word, 1-24 chars, not only whitespace.
    assert isinstance(WORD, str) and WORD.strip() == WORD and WORD
    assert " " not in WORD and "\t" not in WORD and "\n" not in WORD
    assert 1 <= len(WORD) <= 24, f"word must be 1-24 chars, got {len(WORD)}"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)

    # Verify by reading it back: the file must hold exactly the entry word,
    # no trailing newline, no extra bytes.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == WORD, f"entry.txt mismatch: {written!r} != {WORD!r}"
    assert len(written) == len(WORD) == 10


if __name__ == "__main__":
    main()
