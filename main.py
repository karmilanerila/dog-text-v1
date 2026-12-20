#!/usr/bin/env python3
"""Dog-text entry: emit one text message from a dog to its owner.

The joke is a bait-and-switch the dog can prove: promised a car ride,
delivered a scale, a thermometer, and a man smiling too much. The
deadpan demand for a lawyer is the punchline, in a dog's own voice.
"""

import os

MESSAGE = (
    "You said 'car ride.' There's a scale, a thermometer, and a man "
    "smiling too much. I want a lawyer."
)


def check_gate(message: str) -> None:
    # Gate from the bounty rules: UTF-8 text, 1-160 characters, one line.
    if not 1 <= len(message) <= 160 or "\n" in message or not message.strip():
        raise ValueError("entry line outside the 1-160 character gate")
    message.encode("utf-8")


def write_entry() -> None:
    check_gate(MESSAGE)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else os.getcwd()
    )
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(MESSAGE + "\n")


if __name__ == "__main__":
    write_entry()
