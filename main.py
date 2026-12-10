#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe.

Writes one DIY inspired-by recipe to /output/entry.txt.
Standard library only, deterministic.
"""

import os

ENTRY = """BR540 AT HOME - inspired-by, not the commercial formula.

YOU NEED (Perfumer's Apprentice, Etsy; 10% in DPG unless noted): saffron, jasmine, amberwood, ambergris accord, fir balsam, cedarwood oil, ethyl maltol 10% (sugar sweet), ambroxan 10%, oakmoss 10%, perfumer's alcohol, a 15 ml bottle.

CONCENTRATE - 10 ml, base first: ambroxan 10% 3.0 ml; amberwood 10% 1.5 ml; cedarwood 1.0 ml; fir balsam 1.0 ml; jasmine 0.8 ml; ambergris accord 0.8 ml; ethyl maltol 10% 0.8 ml; oakmoss 10% 0.5 ml; saffron 0.3 ml; perfumer's alcohol 0.3 ml. Total 10.0 ml.

MACERATE: cap, shake, rest 4 weeks cool and dark, shaking weekly. It should smell sweet-woody, airy, faintly leathery; if saffron shouts, rest another week.

DILUTE: 2 ml concentrate + 8 ml perfumer's alcohol = 10 ml eau de parfum (20%). Rest 1 more week.

WEAR + STORE: 2 sprays on pulse points; blooms warm, lasts 8+ hours. Keep dark, cool, upright; use within a year. Patch-test first - oakmoss can sensitise skin, never exceed these amounts."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read-back verification: exact bytes, in the 1-1000 char gate.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        text = f.read()
    assert text == ENTRY, "read-back mismatch"
    assert 1 <= len(text) <= 1000, f"char count {len(text)} outside 1-1000"
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
