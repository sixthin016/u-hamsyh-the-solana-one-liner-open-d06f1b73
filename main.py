"""The Solana One-Liner Open — one line of copy pitching Solana.

The pitch is a concrete human story, not a coin or a price chart: a
farmer in Kenya gets paid for her coffee the day it ships instead of
waiting six weeks. The twist lands in the last clause — on Solana the
money arrives before the beans do. Settlement speed is the whole point,
told through one person's day rather than through numbers.

The program writes exactly one line to entry.txt. It is deterministic:
no network, no clock, no randomness, standard library only. Two runs
produce byte-identical output.
"""

import os

ENTRY = "A farmer in Kenya is paid for her coffee the day it ships, not six weeks later — on Solana, the money arrives before the beans do."

MAX_CHARS = 200


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)

    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert text == text.strip(), "entry must not have leading or trailing whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert "\t" not in text, "entry must not contain tabs"
    assert len(text.split()) >= 5, "entry must contain real words, not a bare token"
    assert 1 <= len(text) <= MAX_CHARS, "entry must be 1-200 characters"
    encoded = text.encode("utf-8")
    assert encoded.decode("utf-8") == text, "entry must round-trip as UTF-8"

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    print(f"Wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
