#!/usr/bin/env python3
"""One Line, 2027 — entry program.

Writes the competition entry, a single bold sentence predicting AI in
2027, to the output path (default /output/entry.txt, the path the
make.fun program/v1 harness grades).

Gate (from the kit's RULES.txt / competition.yaml): entry.txt must be
UTF-8 text of 1 to 200 characters, not only white space, a single
sentence. The shipped line is 106 characters, one line, no trailing
newline.
"""

import os
import sys

ENTRY = (
    "In 2027, my AI agent does my job, my laundry and my taxes "
    "\u2014 and still asks me to confirm I am not a robot."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def validate_entry(path):
    """Re-read the written file and enforce the competition gate.

    The sealed scorer requires UTF-8 text of 1 to 200 characters, not
    only white space. Fail loudly with a diagnosable message instead
    of shipping an entry the gate would refuse.
    """
    with open(path, "rb") as handle:
        raw = handle.read()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError(f"entry.txt is not valid UTF-8: {exc}") from exc
    if not 1 <= len(text) <= 200:
        raise ValueError(
            f"entry.txt fails the gate: {len(text)} characters, "
            "must be 1 to 200"
        )
    if not text.strip():
        raise ValueError("entry.txt fails the gate: only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry.txt fails the gate: must be a single line")
    return text


def main(argv):
    output_path = argv[1] if len(argv) > 1 else os.environ.get(
        "ENTRY_OUTPUT", DEFAULT_OUTPUT
    )
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(output_path, "wb") as handle:
        handle.write(data)
    validate_entry(output_path)
    print(f"wrote {len(data)} bytes to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
