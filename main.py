"""Write a short Libre-inspired DIY perfume recipe to /output/entry.txt.

Draft 1 (10 g bottle, rejected): lavender 0.3 g, mandarin 0.2 g,
blackcurrant 0.1 g, petitgrain 0.1 g, orange blossom 0.2 g,
jasmine 0.1 g, musk 0.2 g, vanilla 0.1 g, cedar 0.1 g,
ambergris 0.1 g, alcohol 8.5 g. Problem: several amounts sit at
the limit of a 0.1 g kitchen scale, so one shaky drop swings the
whole blend, and lavender was listed twice (top and heart).

Draft 2 (chosen, 30 g bottle): every amount is a clean multiple
of 0.1 g, fragrance oils total 4.5 g in 25.5 g alcohol (a plain
15% strength), lavender is weighed once and noted as carrying
from top into heart, and musk/ambergris are named as accords,
the form a beginner can actually buy. Steps stay to mixing,
14-day maceration, and one patch-test note.
"""

from pathlib import Path

RECIPE = """Original Libre-inspired perfume - one 30 g bottle (not the proprietary formula)
Need: 30 ml spray bottle, 0.1 g scale, cosmetic-grade oils/accords.
Top: lavender oil 0.8 g; mandarin oil 0.6 g; blackcurrant bud absolute 0.3 g; petitgrain oil 0.3 g.
Heart: orange blossom absolute 0.7 g; jasmine absolute 0.4 g; the lavender carries through.
Base: musk accord 0.5 g; vanilla absolute 0.4 g; cedarwood oil 0.3 g; ambergris accord 0.2 g.
Perfumer's alcohol: 25.5 g. Total: 30.0 g.
Mix: put the bottle on the scale, tare between additions, and add base, then heart, then top, then alcohol. Cap and shake 30 seconds.
Mature: keep in a dark cupboard 14 days, shaking gently once a day in week 1, then rest 2 days before first spray.
Patch test: put one drop on your inner elbow, wait 24 hours, and do not use it if itching, redness or burning occurs."""


def main() -> None:
    assert 1 <= len(RECIPE) <= 800, len(RECIPE)
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(RECIPE, encoding="utf-8")
    except OSError:
        # Local runs may not be able to create /output.
        output = Path("output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
