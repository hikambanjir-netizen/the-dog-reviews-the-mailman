#!/usr/bin/env python3
"""The Dog Reviews the Mailman — make.fun entry.

Writes one funny one-line review that a dog gives the mailman to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Pure Python standard library, no third-party packages.

Gate (from the bounty requirements): /output/entry.txt must hold one
non-blank UTF-8 line under 200 characters — the program asserts all
three before writing, so a bad line fails loudly instead of shipping.
"""

import os
from pathlib import Path

LINE = "He delivers mail to the whole street and not one treat to me. Zero stars. Would bark again."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    assert text, "entry line must not be blank"
    assert "\n" not in text, "entry must be a single line"
    assert len(text) < 200, "entry must be under 200 characters"
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
