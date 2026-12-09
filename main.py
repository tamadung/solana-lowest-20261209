#!/usr/bin/env python3
"""Solana lowest-price call entry.

Writes a tight one-line SOL lowest-price prediction for the next 24 hours
to /output/entry.txt (fallback: out/entry.txt next to this file). Gate:
UTF-8 text, 1-180 characters, not only whitespace.
"""

import os
import sys

ENTRY = (
    "SOL bottoms at $56.40 in the next 24 hours \u2014 the sell-off retests "
    "the $56 support that held on 6 December after $32.76M of DeFi "
    "liquidations."
)


def validate(text):
    """Check the entry against the competition gate."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if not 1 <= len(text) <= 180:
        raise ValueError("entry length %d outside 1-180 characters" % len(text))
    text.encode("utf-8")  # raises if not valid UTF-8-encodable
    if "$56.40" not in text:
        raise ValueError("entry lacks the headline lowest-price call $56.40")
    if text.count("$56.40") != 1:
        raise ValueError("entry must contain exactly one headline price "
                         "($56.40), found %d" % text.count("$56.40"))
    if "$56 support" not in text:
        raise ValueError("entry lacks the concrete $56 support level")
    if "$32.76M of DeFi liquidations" not in text:
        raise ValueError("entry lacks the 5 December liquidation event")
    return True


def _write_entry(path):
    """Write ENTRY to path, creating parent dirs as needed."""
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


def main():
    validate(ENTRY)
    primary = "/output/entry.txt"
    try:
        _write_entry(primary)
        out_path = primary
    except OSError as primary_err:
        fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "out", "entry.txt")
        print("warning: cannot write %s (%s); using fallback %s"
              % (primary, primary_err, fallback), file=sys.stderr)
        try:
            _write_entry(fallback)
        except OSError as fallback_err:
            raise RuntimeError(
                "cannot write entry to %s or fallback %s"
                % (primary, fallback)) from fallback_err
        out_path = fallback
    with open(out_path, "rb") as f:
        written_bytes = f.read()
    if written_bytes != ENTRY.encode("utf-8"):
        raise AssertionError("round-trip mismatch: file bytes differ "
                             "from ENTRY (newline or encoding drift)")
    written = written_bytes.decode("utf-8")
    assert written == ENTRY, "round-trip mismatch: file differs from ENTRY"
    assert len(written) == 141, "unexpected entry length %d" % len(written)
    print("Wrote %s (%d characters)" % (out_path, len(written)))
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
