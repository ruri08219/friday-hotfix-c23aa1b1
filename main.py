#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message — make.fun entry.

Writes exactly one line — the git commit message for a Friday 5 PM
production hotfix — to /output/entry.txt.
Gate: UTF-8 text, 1-100 characters, not only whitespace.
Stdlib only.

Why this line won over the runner-up
("fix: checkout died in the 5pm deploy - reverted at 5:04"):
judged against the brief in order — (1) both are genuine Friday 5 PM
hotfix subjects; (2) this one is shorter, 48 chars vs 55, and names what
broke (checkout) and that it is fixed (revert) in the fewest hard words;
(3) "revert:" is a real commit type and the classic Friday 5 PM hotfix
is a revert of the bad deploy; (4) the wit is drawn from the hour itself
— "back to 4:59" returns the world to one minute before the deploy, the
punchline landing on the last word, instead of a bolted-on Friday gag;
(5) no filler, no ticket noise, no exclamation. The modal "oops, deployed
on Friday" premise is the brief itself, so the fresh angle is the minute:
4:59, not the day.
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
    assert ENTRY == ENTRY.strip(), "entry has leading/trailing whitespace"
    assert "\t" not in ENTRY, "entry contains a tab"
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
