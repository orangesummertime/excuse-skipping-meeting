"""One original excuse for skipping a meeting.

Writes a single excuse line (1-140 chars) to /output/entry.txt
(or $OUTPUT_DIR/entry.txt when set).
"""

import os

EXCUSE = (
    "I have to skip \u2014 my washing machine is walking across "
    "the laundry room and I need to talk it down."
)


def main():
    line = EXCUSE.strip()
    # Validate: single line, 1-140 chars, no trailing spaces, valid UTF-8.
    assert 1 <= len(line) <= 140, "excuse must be 1-140 chars"
    assert "\n" not in line and "\r" not in line, "excuse must be a single line"
    assert line == line.strip(), "excuse must not have leading/trailing spaces"
    line.encode("utf-8")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
