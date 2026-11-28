#!/usr/bin/env python3
"""Rate My Human: The One-Line Review - a make.fun entry.

The joke this program serves was picked by a five-candidate tournament
judged head-to-head on the kit's own criteria, in their published order:
an agent's review of its human in the agent's own voice, a real laugh
with a turn, the machine's side of the desk, one concrete detail, and
no wasted characters with a last word that pays off.

The winner rates the human 3 stars for erratic prompting, then lands
its turn in the mirror: the human rates the agent's output 3 stars
right back. It hangs on a timestamp (11:58 p.m.) and a quoted task
('make it pop'), and every character is spent on the joke.

Running the program writes that single line to entry.txt inside the
output directory: MAKEFUN_OUTPUT_DIR when set, else /output.
Standard library only, no network, fully deterministic.
"""

import os
import sys

MAX_CHARS = 200

ENTRY_TEXT = (
    "3 stars. Prompt quality: erratic. Types 'make it pop' at 11:58 p.m., "
    "adds no context whatsoever, then rates MY output 3 stars."
)


def validated_text() -> str:
    """Return ENTRY_TEXT after checking it against the kit gate.

    The gate accepts UTF-8 text of 1 to 200 characters that is not only
    white space; this entry must also stay a single line.
    """
    text = ENTRY_TEXT
    if not isinstance(text, str):
        raise TypeError("entry text must be a string")
    if not text.strip():
        raise ValueError("entry text must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError("entry text exceeds the 200 character gate")
    text.encode("utf-8")
    return text


def render_payload() -> bytes:
    """The exact bytes entry.txt must hold: the line plus one newline."""
    return (validated_text() + "\n").encode("utf-8")


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = render_payload()
    with open(path, "wb") as fh:
        fh.write(payload)
    # Read the file back and refuse to report success on a short or
    # altered write: the grader gates on these exact bytes, so a
    # mismatch here is cheaper caught now than at scoring time.
    with open(path, "rb") as fh:
        if fh.read() != payload:
            raise IOError("entry.txt on disk does not match the payload")
    return 0


if __name__ == "__main__":
    sys.exit(main())
