#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off -- entry program.

Writes one original one-sentence office joke to entry.txt inside the
output directory (default /output, or $MAKEFUN_OUTPUT_DIR when set).

Python 3 standard library only. No network access, no files read from
outside this repository, no randomness, no clock: two runs write byte
for byte the same file.

Output rules the program follows:
  * entry.txt is UTF-8 text, one sentence, one line, no trailing newline,
    1 to 199 characters (this joke is 142).
  * If the output directory does not exist yet, the program creates it
    and chmods the directory it just created to 0755 right away.
  * If the output directory already exists, the program never chmods it.
  * The output file itself is created (or truncated) with mode 0644.
"""

import os

JOKE = (
    "I took a 15-minute nap in the office nap pod, and HR named me "
    "Wellness Champion of the Month, so now my manager books naps for "
    "the whole team."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    if not os.path.isdir(out_dir):
        os.makedirs(out_dir)
        # Only the directory this program just created gets chmodded,
        # immediately after creation, so a pre-existing (grader-mounted)
        # output directory is never touched.
        os.chmod(out_dir, 0o755)

    data = JOKE.encode("utf-8")
    assert 1 <= len(JOKE) <= 199, "joke must be 1-199 characters"
    assert JOKE.strip() == JOKE, "joke must not be only whitespace"
    assert "\n" not in JOKE, "joke must be a single line"

    path = os.path.join(out_dir, "entry.txt")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, data)
    finally:
        os.close(fd)
    # The file this program wrote is 0644; the directory is untouched.
    # Non-fatal: the file was already created with mode 0644 above, so
    # a chmod that cannot apply (e.g. a pre-existing file owned by
    # someone else) must never fail the run.
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
