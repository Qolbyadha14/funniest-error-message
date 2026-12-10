"""Funniest Error Message for Real Life Wins — entry.

Writes one error message to /output/entry.txt: a single sentence of
at most 25 words, with a realistic error code, about an everyday
human problem. Deterministic, stdlib only, no network, random or clock.

Why this entry: the code is the joke's engine, not decoration —
ISO 8583 response code 51 literally means "insufficient funds", so
the deadpan prefix is one a real system would print. The scene is
concrete and instant (an ATM printing your balance), and the
punchline lands on the last two words: a condolence card. Field
research (40 newest public entries) found the field saturated with
"motivation not found", 47 tabs, snooze alarms, fridges and socks —
no ATM, no self-checkout, no umbrella; the password angle was already
taken twice, so the ATM angle was picked instead.
"""

import os
import sys

ENTRY = "ERROR 51: Insufficient funds, the ATM printed your balance on the receipt, folded it twice, and handed it back like a condolence card."


def validate(text):
    """Gate: 1-180 chars, one sentence, at most 25 words, ASCII."""
    if not (1 <= len(text) <= 180):
        raise ValueError("entry must be 1-180 characters")
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not be blank or padded")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if len(text.split()) > 25:
        raise ValueError("entry must be at most 25 words")
    if not text.isascii():
        raise ValueError("entry must be ASCII")


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
