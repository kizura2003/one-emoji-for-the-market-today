"""One emoji for the market today: the zombie.

Bitcoin has been cut in half this year and slid from the high
fifties to the low forties in a matter of days, yet every dip gets
bought back up within hours. The market is not exactly alive, and
it refuses to stay dead either: it just keeps lurching forward,
arms out, moaning for the next candle. One emoji, nothing else,
and no trailing newline.
"""

import os

# U+1F9DF ZOMBIE: one code point, no variation selector, no ZWJ.
EMOJI = "\U0001F9DF"


def entry_bytes() -> bytes:
    """The exact bytes of the entry: the zombie's UTF-8, nothing more."""
    return EMOJI.encode("utf-8")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Binary mode, so no platform ever translates in a trailing newline.
    with open(path, "wb") as f:
        f.write(entry_bytes())


if __name__ == "__main__":
    main()
