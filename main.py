#!/usr/bin/env python3
"""Write one reusable AI image formula to /output/entry.txt."""

from pathlib import Path

ENTRY = """SAME FACE: FACE+STYLE verbatim; change only [slots]; lock seed, 1st frame = ref.
FACE Mara Vane, 34: long-oval, high cheekbones, close-set grey-green eyes, low straight brows, narrow nose/slight bump, thin upper/full lower lip, mole left jaw, scar through right brow, black centre-part bob, olive, pores, no filter.
STYLE+LIGHT: Portra 400 35mm, grain, matte, deep shadow; ONLY teal #1F4A4A, rust #B3542E, cream, charcoal; key left 45deg, 3200K rim right, no flash/neon.
[FACE]+[STYLE]+[SCENE=rainy cafe]+[POSE=seated]+[WARDROBE=rust coat]+[CAMERA=50mm eye-level waist-up]+[ACTION=cup, gaze left]. Neg: changed eyes/mole/scar, extra fingers, plastic skin, off-palette.
Mara x3: cafe rain/rust coat; night market/cream scarf; rooftop dawn/charcoal jacket - same bob/mole/scar, left key, 3200K rim.
REUSE any character: swap name+FACE only; style, order, negatives frozen.
CHECK: eyes grey-green/close-set? mole/scar/bob? 5 fingers? key left, rim warm? palette exact? grain/pores? Fail: regen slot.
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    out_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    for child in out_dir.iterdir():
        if child.is_file():
            child.unlink()
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
