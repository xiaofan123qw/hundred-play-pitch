"""Saltlight: a four-line game pitch for make.fun's The Hundred-Play Pitch Jam.

The program writes one original game pitch to /output/entry.txt: exactly four
lines (Name, Hook, Core loop, Why replay), plain text, under 800 characters
and 120 words. No network, no randomness, no arguments: the output is fully
deterministic. The pitch is a small, buildable game idea whose replayability
is concrete -- the tide redraws the reefs and fog every night, wrecks surface
with new salvage, and each run starts with a different lamp, so the same
storm never plays the same way twice.
"""

import os

PITCH = (
    "Name: Saltlight\n"
    "Hook: You are the last lighthouse keeper on a drowning archipelago, "
    "and your lamp is the only thing between the ships and the rocks.\n"
    "Core loop: Spot a ship's lantern in the dark, spin the lamp to catch "
    "it, then hold the beam on the ship while you crank the lens and feed "
    "the flame until it clears the reef.\n"
    "Why replay: Every night the tide redraws the reefs and fog, new wrecks "
    "surface with fresh salvage, and you start with a different lamp, a "
    "cracked lens, a hungry flame or a slow crank, so no two storms ever "
    "play the same."
)

MAX_CHARS = 800
MAX_WORDS = 120


def validate(text):
    """Check the pitch against the bounty gate before writing it."""
    if not text or not text.strip():
        raise ValueError("pitch is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "pitch is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    if len(text.split()) > MAX_WORDS:
        raise ValueError(
            "pitch is %d words, over the %d limit" % (len(text.split()), MAX_WORDS)
        )
    lines = text.split("\n")
    if len(lines) != 4:
        raise ValueError("pitch must be exactly 4 lines, got %d" % len(lines))
    labels = ("Name:", "Hook:", "Core loop:", "Why replay:")
    for line, label in zip(lines, labels):
        if not line.startswith(label):
            raise ValueError("line should start with %r: %r" % (label, line))
        if line != line.rstrip():
            raise ValueError("line has trailing whitespace: %r" % line)
    return text


def main():
    text = validate(PITCH)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod("/output/entry.txt", 0o644)
    # Read the file back and confirm it is byte-for-byte what we validated.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        if f.read() != text:
            raise ValueError("written entry.txt does not match the pitch")


if __name__ == "__main__":
    main()
