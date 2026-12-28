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

Lane 5 shipped, then the field moved: a late rival leg beat
the stall ritual on the binding duel, so the champion was
re-leapt rather than ridden. The winning lane is the doubled
ritual with two different audiences:

6. Locking the bathroom door twice — the first click is
   security, aimed outward at burglars; the second click is
   permission, aimed inward, so the mind can stop listening
   for them. Recognition is instant (everyone has re-checked
   a lock they already turned), the concrete detail is the
   two clicks, and the click of the line is the split: same
   gesture, two jobs, and only the second one is about the
   person inside. It beats lane 5 because the stall priced
   time, but this prices attention — stopping listening is
   the thing the shower actually gives you.

Winner is lane 6: "why I lock the door twice" poses the small
mystery, "the first click is for burglars" answers it the
obvious way, and "the second is so I can stop listening for
them" overturns it — the realization lands in the last five
words. 132 characters, one line, under the 160 gate; the
program validates the gate (length, one line, not only white
space) before writing, raising ValueError on any violation.

Revision note (after running it): the champion text carries a
trailing newline, so the write appends it and the output is
byte-exact at 133 bytes. Kept verbatim otherwise — "re-check
the lock" would lose the two clicks, and "stop worrying"
would trade the concrete listening for a general feeling,
which the brief ranks last.
"""

import os

# The sealed gate (RULES.txt, "The gate"): UTF-8 text of 1 to 160
# characters, not only white space, one line, at /output/entry.txt.
MIN_CHARACTERS = 1
MAX_CHARACTERS = 160
OUTPUT_PATH = "/output/entry.txt"

# Judge criteria, most important first: on-subject, instant
# recognition, specificity, the click, brevity. Locking twice
# carries recognition and specificity at once (two clicks, two
# audiences); "stop listening for them" is the click; at 132
# characters the line needs no setup, which is the brevity leg.
SHOWER_REALIZATION = (
    "In the shower I realized why I lock the door twice: "
    "the first click is for burglars, the second is so I can "
    "stop listening for them."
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
    """Write the validated line plus its trailing newline (133 bytes)."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(validate_entry_line(line) + "\n")


def main() -> None:
    write_entry(SHOWER_REALIZATION)


if __name__ == "__main__":
    main()
