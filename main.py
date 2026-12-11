#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe.

Writes one short DIY recipe to /output/entry.txt: an original
Sauvage-inspired formula (bergamot top; Sichuan pepper, lavender and
star anise heart; ambroxan and vanilla base) with measurable
proportions, mixing order, maceration, dilution and safety notes.
Revised after a local run: kept bergamot last in the mixing order
so the citrus top stays bright through maceration.
"""

import os

ENTRY = """Sauvage-inspired DIY: 20 ml, 18% eau de parfum (original formula).
Concentrate 3.6 ml by 1 ml pipette — TOP: Calabrian bergamot FCF oil 1.0 ml. HEART: lavender oil 0.7 ml, Sichuan pepper oil 0.25 ml, star anise oil 0.1 ml. BASE: ambroxan 10% in DPG 1.3 ml, vanilla absolute 0.25 ml. Bergamot opens bright; peppered lavender with a whisper of anise is the spicy heart; dry mineral ambroxan over soft vanilla carries the base.
Mix base first, then heart, bergamot last to keep citrus fresh; swirl 1 minute. Seal and rest concentrate 7 days dark, shaking daily. Add 16.4 ml perfumer's alcohol (96% ethanol): 3.6/20 = 18% final concentration. Macerate 14 more days cool/dark, shake daily week one; coffee-filter if cloudy into a 20 ml sprayer.
Safety: patch-test one spray inside the elbow, wait 24 hours, stop if it itches/reddens. Ethanol is flammable: no flames/stoves nearby, keep capped. Mix ventilated (window/fan), wear gloves; store upright, cool, dark, away from children/sunlight."""


def main() -> None:
    text = ENTRY.strip()
    # The kit's gate: UTF-8 text, 1 to 1000 characters, not only whitespace.
    assert 1 <= len(text) <= 1000, f"entry must be 1..1000 chars, got {len(text)}"
    assert text.strip(), "entry must not be blank"
    text.encode("utf-8")

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
