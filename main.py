"""Write a beginner DIY perfume recipe inspired by Black Opium's public notes."""

import os

RECIPE = """Midnight Coffee Bloom, inspired by Black Opium's public notes. 30.00 g; weigh on a 0.1 g scale:
Top: ethyl 2-methylbutyrate 10% in DPG (pear) 0.40 g; pink pepper CO2 0.20 g.
Heart: black coffee absolute 10% 1.60 g; jasmine absolute 10% 0.80 g; orange blossom absolute 10% 0.70 g.
Base: vanilla absolute 10% 1.00 g; vanillin 0.30 g; patchouli oil 0.40 g; cedarwood oil 0.30 g.
Perfumer's alcohol (190-proof ethanol) 24.30 g.
Method: dissolve vanillin in the alcohol in a glass bottle. Add base, heart, then top, swirling after each. Cap, label, macerate 3-4 weeks cool and dark, shaking daily in week one. Chill overnight, coffee-filter if sediment forms, cure 1 week.
Safety: patch-test a drop inside the elbow for 24 hours; stop if itching or redness appears. Avoid eyes and broken skin. Flammable; keep from flames, children and pets. The 10% dilutions make strong absolutes weighable and gentler. Pear and pepper open it, coffee and white flowers bloom, vanilla, patchouli and cedar dry it down.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
