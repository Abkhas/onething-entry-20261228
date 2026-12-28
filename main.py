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

Lane 3 shipped first, sharpened: counting tiles to avoid the
email, tile forty, the decision to quit already made. It is
specific and the click is real, but re-reading it against the
brief, its recognition leg is the weak one: counting tiles is
something some people do, and quitting over an email is one
person's stakes. The reader admires it more than they nod.

5. The stall ritual — repeating a step you know is finished
   (second shampoo, re-washing, standing under water already
   rinsed) to delay whatever waits outside the bathroom. This
   is the lane everyone has lived: the body keeps the routine
   going while the mind admits why. The concrete detail is the
   redundant second shampoo; the click is naming what it buys —
   not cleanliness, minutes; and the stakes need no setup,
   because a sleeping house waking up is a deadline every
   reader has raced.

Winner is lane 5: "the tell" does the detective work in two
words, "wasn't getting cleaner" kills the innocent explanation,
and "buying four more minutes" prices the stall exactly — four,
not "a few", because a priced number is specificity the brief
ranks above a general truth. 115 characters, one line, under
the 160 gate; the program validates the gate (length, one
line, not only white space) before writing, raising ValueError
on any violation.

Revision note (after running it): the champion text carries a
trailing newline, so the write appends it and the output is
byte-exact at 116 bytes. Kept verbatim otherwise — softening
"the tell" to "when I knew" would lose the click, and rounding
"four more minutes" to "a little time" would trade the priced
specificity for a general truth, which the brief ranks last.
"""

import os

# The sealed gate (RULES.txt, "The gate"): UTF-8 text of 1 to 160
# characters, not only white space, one line, at /output/entry.txt.
MIN_CHARACTERS = 1
MAX_CHARACTERS = 160
OUTPUT_PATH = "/output/entry.txt"

# Judge criteria, most important first: on-subject, instant
# recognition, specificity, the click, brevity. The second
# shampoo carries recognition and specificity at once; "the tell"
# plus "buying four more minutes" is the click; at 115 characters
# the line needs no setup, which is the brevity leg.
SHOWER_REALIZATION = (
    "The second shampoo was the tell: I wasn't getting cleaner, "
    "I was buying four more minutes before the house woke up."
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
    """Write the validated line plus its trailing newline (116 bytes)."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(validate_entry_line(line) + "\n")


def main() -> None:
    write_entry(SHOWER_REALIZATION)


if __name__ == "__main__":
    main()
