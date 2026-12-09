#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message — make.fun entry.

Writes exactly one line — the git commit message for a Friday 5 PM
production hotfix — to /output/entry.txt.
Gate: UTF-8 text, 1-100 characters, not only whitespace.
Stdlib only.
"""

import os

ENTRY = "revert: 5pm deploy broke checkout - back to 4:59"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    # Gate checks before writing: 1-100 chars, non-blank.
    assert 1 <= len(ENTRY) <= 100, "entry length %d outside 1-100" % len(ENTRY)
    assert ENTRY.strip(), "entry is blank"
    assert "\n" not in ENTRY, "entry must be exactly one line"
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    # Verify what was written: bytes match and mode is 0644 (readable).
    with open(path, "rb") as f:
        written = f.read()
    assert written == data, "written bytes differ from entry"
    mode = os.stat(path).st_mode & 0o777
    assert mode == 0o644, "output mode %o, expected 0644" % mode


if __name__ == "__main__":
    main()
