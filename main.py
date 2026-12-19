#!/usr/bin/env python3
"""Kitchen Perfumery: an inspired-by Black Opium recipe.

One text of at most 1000 characters, judged two at a time on
accuracy to the public notes first, then sensible grams, safe
beginner steps and clarity. Every scent material is a ready-made
10% dilution weighed in half grams, so a kitchen scale can weigh
the batch and the finished perfume stays a mild ~6%. Reviewed
2026-12-19 evening: 912 characters, inside the 1000 gate.
"""

from pathlib import Path

ENTRY = """Black Opium-inspired beginner perfume, ~30ml
Coffee+vanilla lead, jasmine+orange blossom heart, pear+pink pepper top, patchouli+cedar base.
Buy each scent as a ready 10% dilution in perfumer's alcohol; obey supplier IFRA skin limits (use less if lower).
Weigh on a kitchen scale into clean glass:
black coffee absolute 3.5g
vanilla absolute 3.5g
jasmine absolute 2g
orange blossom absolute 2g
skin-safe pear accord 1.5g
pink pepper oil 0.5g
patchouli oil 1g
cedarwood oil 1g
perfumer's alcohol, 190-proof, 10g
Total 25g (~30ml, ~6% scent).
Stir, funnel into a dark 30ml spray bottle, cap, shake gently. Macerate cool and dark 3 weeks, shaking daily in week 1; then cure/rest 1 week. If cloudy, let it settle and decant the clear part.
Patch-test safety: 1 spray inside the elbow, wait 24 hours; wash off and do not use if itchy or red. External use only; avoid eyes and broken skin; keep from flame and children."""


def main() -> None:
    out_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
