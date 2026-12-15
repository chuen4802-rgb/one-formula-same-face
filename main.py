#!/usr/bin/env python3
"""One Formula, Same Face entry.

Version comparison (drafts written before finalising):
- Draft A (Mara Voss, strong face/light lock): concrete checkable face
  (long-oval, one-eye spacing, left brow notch, straight nose, mole by
  right mouth corner, freckles, widow's peak) + 5500K side key. Won on
  criteria 2-3, but checklist was vague ("looks similar") and 1955 chars.
- Draft B (June Park, checklist-heavy): quantified checks (>=85% likeness,
  palette, five fingers) won criterion 5, but style/light was generic
  ("soft cinematic") and slots had no defaults, losing criteria 3-4.
- Final (991 chars) merges A's face/light lock with B's pass/fail numbers
  and named slots with defaults, so pose/wardrobe/camera/scene swap freely
  and a new character only replaces the FACE block.
"""
import os

ENTRY = """FORMULA:verbatim,change [slots] only;new character=replace FACE only.
FACE:Mara Voss,34;long-oval,square-soft jaw;hazel almond eyes 1-eye-width apart,hooded;straight brows,notch left tail;straight narrow nose,round tip;thin upper/full lower lip,mole 5mm right of mouth;fair pored skin,nose/cheek freckles;dark centre-part,widow's peak.No beautify.
STYLE+LIGHT:photoreal 35mm,grain;teal shadows,amber skin,muted-red accent;5500K soft key camera-left 45°,cool rim right;low contrast,lifted blacks,neutral temp,no neon/HDR.
TEMPLATE:[FACE]+[POSE=stand,gaze lens]+[WARDROBE=cream knit]+[SCENE=studio]+[CAMERA=85mm eye-level waist-up]+[STYLE+LIGHT];not lookalike.
SCENES:1 studio,arms crossed;2 rainy cafe,with cup,olive trench,50mm;3 rooftop dusk,walking,rust scarf,35mm full-body.Mole/notch/freckles/left-key unchanged.
CHECK(FAIL=regen,PASS/FAIL each):eyes almond+spacing?mole/notch side?likeness>=85% vs ref?5 unfused fingers?key left/rim right?no palette creep?pores+grain,no plastic/blotch?"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
