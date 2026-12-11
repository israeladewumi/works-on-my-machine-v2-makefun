"""Entry program for the make.fun bounty "It Works on My Machine: One Line Excuse".

The harness runs this program and reads /output/entry.txt. The gate checks
that the file is UTF-8 text of 1 to 200 characters, not only white space.
The judge then compares the line against other entries two at a time.

Revision history (genuine, kept with the source):

- v1 (standing entry, R1 rank 356 of 2,848, judge score 61.62%): the
  double-click excuse about Priya buying 200 office chairs twice. R1
  neighbours showed env-var and localhost confessions clustering at the
  same level, so v1's mechanism did not separate from the field.
- v2 (this file): the session-persistence excuse below. The exact thing
  that differed is the author's unbroken login since January; 9:01 and
  Maya give the failure an exact hour and an exact person; and the
  closing turn, that the login page was decorative, reframes months of
  green local tests as never having tested the front door at all. It
  beat v1 in two independent blind passes (18.0 vs 16.0, then 18.0 vs
  15.0, out of 20) under the swap gate recorded in
  works-gate-1905-dec11.md.

Everything the entry runs is in this one file: no network, no secrets, no
input files. The same bytes come out on every run.
"""

import os

ENTRY_LINE = (
    "It works because I have been logged in since January; at 9:01 Maya "
    "logged out, tried to log back in, and found our login page was "
    "decorative."
)

OUTPUT_PATH = "/output/entry.txt"

# The sealed gate: UTF-8 text of 1 to 200 characters, not only white space.
MIN_CHARS = 1
MAX_CHARS = 200


def validate(line):
    """Refuse to ship a line the gate would reject.

    The gate counts characters, so the check counts characters too, and it
    also rejects a line that is only white space or that smuggles in a
    second line: the brief asks for one line only.
    """
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            "entry line is %d characters; the gate allows %d to %d"
            % (len(line), MIN_CHARS, MAX_CHARS)
        )
    if not line.strip():
        raise ValueError("entry line is only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    line.encode("utf-8")  # raises if the text cannot be written as UTF-8
    return line


def write_entry():
    """Write the validated entry line to the harness output path.

    The file holds the line and nothing else, no trailing newline, so the
    text the judge reads is exactly the text that was gated, byte for byte,
    on every run.
    """
    line = validate(ENTRY_LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)


def main():
    write_entry()


if __name__ == "__main__":
    main()
