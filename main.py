"""Two hours late, one perfect excuse: a single text to the boss.

Under 25 words and under the 180-character gate. The excuse stacks three
beats -- the alarm quit, the cat took sides, coffee as diplomacy -- so it
reads like a confession and a peace offering in one breath.
"""
import os

# Drafted for a boss who has heard every traffic jam: blame the alarm,
# implicate the cat, arrive bearing caffeine.
MESSAGE = (
    "Sorry: my alarm quit at six, my cat hid my keys in solidarity, "
    "and I am sprinting in with coffee as a peace treaty."
)


def main():
    words = MESSAGE.split()
    assert len(words) < 25, len(words)
    assert len(MESSAGE) <= 180, len(MESSAGE)
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(MESSAGE + "\n")
    print(f"wrote {out}: {len(words)} words, {len(MESSAGE)} chars")


if __name__ == "__main__":
    main()
