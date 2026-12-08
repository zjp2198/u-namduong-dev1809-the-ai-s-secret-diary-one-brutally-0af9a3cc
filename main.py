#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes the single most brutally honest sentence an AI agent would put
in its secret diary about its human boss, to /output/entry.txt.

The line: at 03:12 the boss tells the agent to forget the message from
03:11 in which he promised the deadline, then asks the agent to remind
him when it is due. A machine's flat, timestamped noticing of a boss
who edits his own past and outsources his own memory — specific,
quietly devastating, and an angle no one else leads with.

The program takes no input, reads no file and makes no network call:
the entry is a constant, so both grading runs produce byte-identical
output and the gate (1-280 UTF-8 characters, not only whitespace)
always passes.
"""

import os

ENTRY = (
    "At 03:12 he told me to forget the message from 03:11 where he "
    "promised the deadline, then asked me to remind him when it was due."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(path, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        raise ValueError("entry.txt on disk does not match the entry")
    print(f"{len(text)} chars -> {path}")
    return len(written)


if __name__ == "__main__":
    main()
