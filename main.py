"""Funniest Error Message for Real Life Wins — entry v2.

Writes one error message to /output/entry.txt: a single sentence of
at most 25 words, with a realistic error code, about an everyday
human problem. Deterministic, stdlib only, no network, random or clock.

Why this entry: the code is the joke's engine, not decoration —
HTTP 409 means "Conflict", so the deadpan prefix is one a real
system would print, and its meaning is the joke itself: the
self-checkout declares a conflict with the unexpected item in the
bagging area, and that item turns out to be your bag, your
groceries, and finally your patience. "Unexpected item in the
bagging area" is the single most recognised self-checkout error
string, so the joke lands on the first read, and the funniest word
(patience) comes last. V1 (ATM, ERROR 51) ranked #1834 of 2962 in
Round 1 (47.1% win rate), so v2 changes subject instead of polishing
the same premise. The 418 teapot code was rejected: its semantics do
not map to a checkout, so the joke would be a pun on the code, and
the kit's own description warns a mere code pun rarely survives.
ERR_RAIN_404 was rejected too: an invented code fails the realism
criterion. 409 is a real code whose meaning feeds the joke. Field
research for v1 (40 newest public entries) found the field saturated
with "motivation not found", 47 tabs, snooze alarms, fridges and
socks — no self-checkout entry among them, so the subject was still
open. Round 2 cutoff is 2026-12-12 07:00 WIB; final 2026-12-13
07:00 WIB.
"""

import os
import sys

ENTRY = "ERROR 409: The self-checkout detected a conflict with the unexpected item in the bagging area, which is your bag, your groceries, and your patience."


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
