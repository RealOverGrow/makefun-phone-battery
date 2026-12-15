#!/usr/bin/env python3
"""A dying battery's verdict: Grandma's voicemail vs airport carpets.

Writes exactly one line to $OUTPUT_DIR/entry.txt (default /output).
Nothing else is written anywhere; the repo tree may be read-only.
"""
import os

ENTRY = (
    "3%: Grandma's 6-minute voicemail was 'too long,' but 47 minutes "
    "ranking airport carpets was essential, Leo — tell her I tried."
)


def main() -> None:
    # Gate: /output/entry.txt is UTF-8 text of 1 to 200 characters,
    # not only white space. Brief: one line, 25 words or fewer.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, gate is 1-200"
    assert ENTRY.strip() and "\n" not in ENTRY
    assert len(ENTRY.split()) <= 25, f"entry is {len(ENTRY.split())} words, brief is <=25"
    ENTRY.encode("utf-8")  # must be valid UTF-8 text
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
