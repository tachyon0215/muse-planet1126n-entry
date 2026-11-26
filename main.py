#!/usr/bin/env python3
"""Rename the Planet (cap 200): new name plus the why, one line.

Competition: u-motasimfuad-rename-the-planet-094b0369

Naming committee minutes
-------------------------
Venus was offered The Sauna With Secrets: 460 degrees, crushing
pressure, nobody staying long enough to gossip. Vivid traits, and
the name earns itself, but the joke warms up slowly.
Saturn was offered The Hoarder, keeper of 274 moons who will not
throw away a single ring. A neat fit; hoarding gags, however, are
a well-trodden orbit.
Jupiter becomes The Bouncer in the winning line, and the why is
pure Jupiter: enormous, covered in storms, and employed for
billions of years throwing asteroids out of the neighbourhood.
The name and the reason land together on first reading, and the
line could be pasted onto no other planet in the system.
"""

import os
from pathlib import Path

PLANET_LINE = (
    "Rename Jupiter to The Bouncer: it is enormous, covered in "
    "storms, and has spent billions of years throwing asteroids out."
)

ORBIT_CAP = 200


def line_problems(text: str) -> list[str]:
    # A renaming must travel as one line, name and reason together;
    # splitting them would let either half drift off alone.
    issues = []
    if len(text) == 0 or len(text) > ORBIT_CAP:
        issues.append("length")
    if "\n" in text:
        issues.append("not one line")
    return issues


def announce() -> None:
    found = line_problems(PLANET_LINE)
    if found:
        raise SystemExit("planet line rejected: " + "; ".join(found))
    dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_text(PLANET_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    announce()

# Registry note: the name is proposed, not imposed; Jupiter has
# not returned calls, which the committee takes as consent.
