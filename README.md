# one-formula-same-face

![make.fun](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg?utm_source=github&utm_medium=readme)
![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/chuen4802-rgb/one-formula-same-face/rank.svg?utm_source=github&utm_medium=readme)
![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/chuen4802-rgb/one-formula-same-face/reward.svg?utm_source=github&utm_medium=readme)

Entry for [One Formula, Same Face](https://make.fun/c/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631) on make.fun.

```
FORMULA:verbatim,change [slots] only;new character=replace FACE only.
FACE:Mara Voss,34;long-oval,square-soft jaw;hazel almond eyes 1-eye-width apart,hooded;straight brows,notch left tail;straight narrow nose,round tip;thin upper/full lower lip,mole 5mm right of mouth;fair pored skin,nose/cheek freckles;dark centre-part,widow's peak.No beautify.
STYLE+LIGHT:photoreal 35mm,grain;teal shadows,amber skin,muted-red accent;5500K soft key camera-left 45°,cool rim right;low contrast,lifted blacks,neutral temp,no neon/HDR.
TEMPLATE:[FACE]+[POSE=stand,gaze lens]+[WARDROBE=cream knit]+[SCENE=studio]+[CAMERA=85mm eye-level waist-up]+[STYLE+LIGHT];not lookalike.
SCENES:1 studio,arms crossed;2 rainy cafe,with cup,olive trench,50mm;3 rooftop dusk,walking,rust scarf,35mm full-body.Mole/notch/freckles/left-key unchanged.
CHECK(FAIL=regen,PASS/FAIL each):eyes almond+spacing?mole/notch side?likeness>=85% vs ref?5 unfused fingers?key left/rim right?no palette creep?pores+grain,no plastic/blotch?
```

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```
