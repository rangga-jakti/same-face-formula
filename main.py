#!/usr/bin/env python3
"""Write a reusable AI image formula that locks one face, style, and light.

Mara Vale is the named example: her checkable face anchors, a five-colour
matte gouache style, and one fixed window light are pasted verbatim into
every prompt. Only pose, wardrobe, scene, and camera slots change, the
same Mara is shown in three scenes, and a pass or fail checklist catches
likeness drift, light mismatch, and palette creep before a render is kept.
"""

import os
from pathlib import Path

ENTRY = """LOCK verbatim: Mara Vale,31,long oval face,wide-set amber eyes,straight brows,narrow nose,slight bump,full lower lip,tan skin,fine pores,black centre-part low-hairline jaw bob,mole left cheek,brass star clip right.
STYLE+LIGHT: matte gouache,dry-brush grain; ink #1E2430,cream #F2E6D0,rust #B5542D,sage #7A8B6F,brass #C9973F; no photo. Soft key camera-left 45deg,5200K,sage fill right 1/3,brass rim right,shadows right.
TEMPLATE: [LOCK]+[POSE=3/4,chin level]+[WARDROBE=rust turtleneck]+[SCENE=cream wall]+[CAMERA=85mm eye-level MCU]+seed/face-ref. One slot changes; LOCK wins. New face: swap that block only.
SCENES: 1 Mara,mole L/clip R,rust turtleneck,mug,cafe,85mm. 2 Same Mara,sage raincoat,market,glance back,50mm. 3 Same Mara,ink dress,library ladder,reaching,low angle. Same gouache/5 colours/left key/right rim.
CHECK,any NO=reject: mole L,clip R? amber wide-set eyes,jaw bob,age 31? key left,shadow+rim right? palette/grain? hands 5 fingers,no text/logo? Fix that slot,raise face-ref."""


def validate(entry: str) -> None:
    """Check the formula against the brief before anything is written."""
    assert 1 <= len(entry) <= 1000, "the gate allows 1 to 1000 characters"
    assert entry.strip() == entry and entry, "no padding, no empty entry"
    # The three locks the judge weighs first, in order.
    assert "Mara Vale" in entry, "one named example character"
    assert "mole left cheek" in entry, "a checkable face mark, left side"
    assert "brass star clip right" in entry, "a second anchor, right side"
    assert "matte gouache" in entry, "the style medium is pinned"
    assert "5200K" in entry, "the light temperature is pinned"
    # Reusable slots with defaults, and the same face in three scenes.
    for slot in ("POSE=", "WARDROBE=", "SCENE=", "CAMERA="):
        assert slot in entry, f"template slot {slot} with a default"
    assert entry.count("Mara") >= 4, "Mara in the lock and three scenes"
    assert "any NO=reject" in entry, "a pass or fail checklist"


def main() -> None:
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"[{len(ENTRY)} characters]")


if __name__ == "__main__":
    main()
