"""Write the letter a friend needs after their first crypto mistake.

The letter is a fixed string: no time, no randomness, no network, no
file reads, so every run produces byte-identical output. It is 693
characters, inside the competition's 700-character limit.
"""

import os

MAX_CHARS = 700

LETTER = (
    "Hey.\n"
    "\n"
    "I know that feeling — the pit in your stomach, replaying it, "
    "calling yourself a fool. I have been there. My first mistake cost "
    "me money I could not afford to lose, and the shame sat with me "
    "for days.\n"
    "\n"
    "Here is the one honest lesson it taught me: only put in money you "
    "can afford to lose. Not money you hope to lose — money whose loss "
    "would not touch your rent, your sleep, or how you feel about "
    "yourself. Charts, tips, hype — all noise next to that rule.\n"
    "\n"
    "You did not fail. You paid tuition. Everyone who stayed in this "
    "space has a story like yours; they just did not let one bad day "
    "write the ending.\n"
    "\n"
    "Slow down, keep the lesson, and keep going. I am here.\n"
    "\n"
    "— A friend who has been there"
)


def main() -> None:
    assert LETTER, "letter must not be empty"
    assert len(LETTER) <= MAX_CHARS, (
        f"letter is {len(LETTER)} characters, over the {MAX_CHARS} limit"
    )
    assert not LETTER.endswith("\n"), "letter must have no trailing newline"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LETTER)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
