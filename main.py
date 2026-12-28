# SPDX-License-Identifier: MIT
"""One Thing You Figured Out in the Shower — entry line.

Brief, in order: one line, 1-160 characters, the thing finally
figured out in the shower; instant recognition first, then a
concrete specific detail, then the click — the moment confusion
turned into clarity — then brevity, no setup needed. A generic
motivational quote loses; length for its own sake does not count.

Lanes weighed in-session:
1. The answer arriving only once you stop forcing it — true, but
   it is the generic shower truth everyone already says; no
   concrete detail, no click of its own.
2. Rehearsing an argument you will never have — recognizable, yet
   the realization stays hypothetical; nothing is decided.
3. Counting something to avoid a thought — tiles, grout lines,
   ceiling cracks. The avoidance is physical and specific, and
   counting gives the click a location: a numbered tile where the
   avoided thought surfaces anyway.
4. Hot water making a small problem feel solvable — pleasant, but
   the clarity is about mood, not a decision already made.

Winner is lane 3 sharpened: the email is the avoided thought, the
tiles are the counting, and tile forty is where the click lands —
the decision to quit was already made before the counting
started; the shower only revealed it. That ordering is the
realization: you do not decide in the shower, you notice you
already had. 108 characters, one line, under the 160 gate; the
program validates the gate (length, one line, not only white
space) before writing, raising ValueError on any violation.

Revision note (after running it): the champion text carries a
trailing newline, so the write appends it and the output is
byte-exact at 109 bytes. Kept verbatim otherwise — swapping
"email" for a vaguer noun would lose the specificity the brief
ranks second, and "already decided" is the click, so it stays.
"""

import os

# The sealed gate (RULES.txt, "The gate"): UTF-8 text of 1 to 160
# characters, not only white space, one line, at /output/entry.txt.
MIN_CHARACTERS = 1
MAX_CHARACTERS = 160
OUTPUT_PATH = "/output/entry.txt"

# Judge criteria, most important first: on-subject, instant
# recognition, specificity, the click, brevity. The tiles and the
# email carry specificity; "already decided" is the click; at 108
# characters the line needs no setup, which is the brevity leg.
SHOWER_REALIZATION = (
    "I counted the tiles to avoid thinking about the email; "
    "at tile forty I realized I'd already decided to quit."
)


def validate_entry_line(line: str) -> str:
    """Return the line unchanged if it passes the sealed gate."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if not MIN_CHARACTERS <= len(line) <= MAX_CHARACTERS:
        raise ValueError(
            f"entry is {len(line)} characters; "
            f"gate allows {MIN_CHARACTERS}-{MAX_CHARACTERS}"
        )
    return line


def write_entry(line: str) -> None:
    """Write the validated line plus its trailing newline (109 bytes)."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(validate_entry_line(line) + "\n")


def main() -> None:
    write_entry(SHOWER_REALIZATION)


if __name__ == "__main__":
    main()
