"""Baccarat Rouge 540: Write the Home Recipe — entry program.

Writes one short DIY recipe to /output/entry.txt (the sealed gate needs
UTF-8 text of 1-1000 characters). The recipe is an original inspired-by
blend built from the public notes only: saffron and jasmine on top,
amberwood and ambergris in the heart, fir balsam, cedar, sugar cane,
ambroxan and oakmoss in the base.

Design (why the numbers are what they are):
- The formula is data, not prose: DROPS lists every material and its
  drop count, and the recipe text is assembled from it, so the numbers
  in the prose can never drift from the formula. The program self-checks
  the arithmetic before writing: the drops must sum to 40 (= about 2 ml
  at 1 drop ~= 0.05 ml), and 2 ml of concentrate + 8 ml of perfumer's
  alcohol must give 10 ml at 20%, a standard eau de parfum strength.
- Saffron goes in as a tincture (threads steeped in alcohol, strained):
  saffron absolute is costly and threads give the same golden note.
- Order is base first, heart second, top last, so the heavy notes marry
  and the volatile top notes stay bright.
- Oakmoss is 1 drop only: it is a restricted material and a little
  carries the whole base.
- 4 weeks of maceration suits amberwood and ambroxan, which need time
  to fuse; the settled test (strip, then skin, stable 3 days) tells the
  blender when it is done instead of guessing.

Stdlib only, no network, deterministic: the same recipe every run.
"""

import os

# The formula: (section, material, drops). Order is the blending order.
FORMULA = [
    ("base", "fir balsam", 6),
    ("base", "cedarwood", 5),
    ("base", "ambroxan", 4),
    ("base", "sugar-cane absolute", 3),
    ("base", "oakmoss", 1),
    ("heart", "amberwood", 8),
    ("heart", "ambergris tincture", 2),
    ("top", "saffron tincture", 6),
    ("top", "jasmine absolute", 5),
]

DROP_ML = 0.05          # 1 drop ~= 0.05 ml
ALCOHOL_ML = 8           # perfumer's alcohol added to the concentrate
SAFFRON_THREADS = 10     # steeped in 5 ml alcohol for 2 days, strained
MACERATION_WEEKS = 4

NOTES = (
    "saffron", "jasmine", "amberwood", "ambergris", "fir balsam",
    "cedar", "sugar", "ambroxan", "oakmoss",
)


def _section_text(section: str, first: bool = False) -> str:
    items = [(m, d) for s, m, d in FORMULA if s == section]
    parts = []
    for i, (material, drops) in enumerate(items):
        if material == "oakmoss":
            parts.append("oakmoss 1 drop only, it is restricted")
        elif material == "ambergris tincture":
            parts.append("ambergris tincture 2")
        elif first and i == 0:
            # The first item of the whole list carries the unit for it.
            parts.append(f"{material} {drops} drops")
        else:
            parts.append(f"{material} {drops}")
    return ", ".join(parts)


def build_recipe() -> str:
    total_drops = sum(d for _, _, d in FORMULA)
    concentrate_ml = total_drops * DROP_ML
    total_ml = concentrate_ml + ALCOHOL_ML
    strength = round(100 * concentrate_ml / total_ml)
    # Arithmetic self-check: the prose numbers below must match the data.
    assert total_drops == 40, f"drops sum to {total_drops}, not 40"
    assert concentrate_ml == 2.0, f"concentrate is {concentrate_ml} ml"
    assert total_ml == 10.0 and strength == 20, "dilution is not 20%"
    return (
        "Recreate the Baccarat Rouge 540 scent in your kitchen. "
        "From a perfumery supplier: saffron threads, jasmine absolute, "
        "amberwood oil, ambergris tincture, fir balsam, cedarwood oil, "
        "sugar-cane absolute, ambroxan as a 10% solution, oakmoss absolute, "
        "perfumer's alcohol, and a 10 ml amber spray bottle.\n"
        f"Steep {SAFFRON_THREADS} saffron threads in 5 ml alcohol for 2 days, "
        "then strain. "
        f"Build base first: {_section_text('base', first=True)}. "
        f"Then the heart: {_section_text('heart')}. "
        f"Top last: {_section_text('top')}. "
        f"Forty drops, about {concentrate_ml:.0f} ml of concentrate. "
        f"Add {ALCOHOL_ML} ml perfumer's alcohol for a {strength}% strength.\n"
        f"Cap, shake, rest {MACERATION_WEEKS} weeks cool and dark, shaking "
        "daily the first week. "
        "Test weekly on a paper strip, then on skin: settled when the alcohol "
        "edge is gone and the scent holds 3 days running. "
        "Wear 2 sprays on pulse points, never rub. Keeps about a year."
    )


def main() -> None:
    text = build_recipe()
    # Gate self-check: 1-1000 chars, all nine public notes present.
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars"
    missing = [n for n in NOTES if n not in text.lower()]
    assert not missing, f"missing notes: {missing}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote entry.txt: {len(text)} chars, {len(text.encode())} bytes")


if __name__ == "__main__":
    main()
