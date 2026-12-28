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
program asserts the gate before writing.

Revision note (after running it): the champion text carries a
trailing newline, so the write appends it and the output is
byte-exact at 109 bytes. Kept verbatim otherwise — swapping
"email" for a vaguer noun would lose the specificity the brief
ranks second, and "already decided" is the click, so it stays.
"""

import os

TEXT = (
    "I counted the tiles to avoid thinking about the email; "
    "at tile forty I realized I'd already decided to quit."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, f"text is {len(TEXT)} characters"
    assert "\n" not in TEXT, "text must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
