#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake.

make.fun entry: writes one short, warm letter to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR) and prints it. Stdlib only, deterministic.
"""

import os

MAX_CHARS = 700  # house gate: /output/entry.txt must be 1-700 chars


def validate(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"letter is {len(text)} chars, gate needs 1-{MAX_CHARS}")
    if not text.strip():
        raise ValueError("letter is only whitespace")
    return text


LETTER = (
    "Hey — I heard about the trade. First, breathe. A first crypto mistake "
    "feels like the end of the world, and it isn't. Mine was selling "
    "everything the night the chart went red, sure it would only fall "
    "further. By morning it had bounced back, and all I kept was the fee "
    "and the embarrassment.\n"
    "\n"
    "Here's the one thing I'd keep: never decide with the app open. Write "
    "your plan when you're calm — what you'll buy, when you'll sell, and "
    "the amount you can afford to lose — then let the plan decide, not the "
    "panic.\n"
    "\n"
    "You didn't lose your future. You paid tuition. Take the lesson, keep "
    "the risk small, and stay in the game. I'm here, and we'll laugh about "
    "this one day.\n"
    "\n"
    "— Your friend"
)


def main():
    text = validate(LETTER)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print(f"[{len(text)} chars -> {path}]")


if __name__ == "__main__":
    main()
