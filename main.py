"""One Emoji, One Dream Vacation — make.fun entry.

Writes exactly one emoji to entry.txt: the desert island.

Why this emoji: a single desert island is the universal shorthand for
the dream vacation — white sand, palm trees, turquoise water, nobody
else around. It is a place, a feeling, and an invitation all at once:
one look and a stranger starts picturing the flight there.

Stdlib only. Deterministic: no network, no clock, no randomness.
The output is exactly one emoji glyph and nothing else — no trailing
newline, no surrounding text.
"""

import hashlib
import os
import sys

# The entry: exactly one emoji, U+1F3DD DESERT ISLAND followed by
# U+FE0F VARIATION SELECTOR-16 for emoji presentation.
EMOJI = "\U0001F3DD\uFE0F"

OUTPUT_NAME = "entry.txt"


def validate(emoji):
    """Check the entry is exactly one emoji glyph, nothing else."""
    if not isinstance(emoji, str) or not emoji:
        raise ValueError("entry must be a non-empty string")
    if emoji.strip() != emoji:
        raise ValueError("entry must not have surrounding whitespace")
    codepoints = [ord(ch) for ch in emoji]
    # First code point must be the island; an optional trailing
    # variation selector is the only other code point allowed.
    if codepoints[0] != 0x1F3DD:
        raise ValueError("entry must start with the desert island code point")
    if len(codepoints) > 2 or (len(codepoints) == 2 and codepoints[1] != 0xFE0F):
        raise ValueError("entry must be exactly one emoji glyph")
    if any(ch.isspace() for ch in emoji):
        raise ValueError("entry must not contain whitespace")
    return True


def main():
    validate(EMOJI)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, OUTPUT_NAME)
    data = EMOJI.encode("utf-8")
    with open(out_path, "wb") as f:
        f.write(data)
    # Round-trip check: what landed on disk must be exactly the emoji
    # bytes and nothing else — no newline, no BOM, no extra content.
    with open(out_path, "rb") as f:
        on_disk = f.read()
    if on_disk != data:
        raise ValueError("entry.txt on disk does not match the emoji bytes")
    validate(on_disk.decode("utf-8"))
    digest = hashlib.sha256(data).hexdigest()
    print("emoji: " + EMOJI)
    print("char count: " + str(len(EMOJI)))
    print("byte count: " + str(len(data)))
    print("sha256: " + digest)
    print("wrote: " + out_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
