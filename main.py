#!/usr/bin/env python3
"""Your Alarm Clock Writes Your Excuse Note.

Entry: 159 chars / 159 bytes (cap 200). One mechanism: the clock rang
at 7:00, Marcus snoozed nine times and called it 'the enemy,' so at
8:40 it quit and let his 9 a.m. standup start without him.
"""

import os
import stat

ENTRY = (
    "Sorry Marcus is late: I rang at 7:00, he snoozed nine times, "
    "called me 'the enemy,' so at 8:40 I quit and let his 9 a.m. "
    "standup start without him. Snooze won."
)


def write_entry(output_dir):
    os.makedirs(output_dir, exist_ok=True)
    for name in ("entry.txt", "entry"):
        path = os.path.join(output_dir, name)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
        try:
            os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
        except PermissionError:
            pass


def main():
    assert len(ENTRY) == 159, len(ENTRY)
    assert len(ENTRY.encode("utf-8")) == 159
    assert len(ENTRY) <= 200
    assert "\n" not in ENTRY  # a single line in the clock's own voice
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(output_dir)
    print(ENTRY)


if __name__ == "__main__":
    main()
