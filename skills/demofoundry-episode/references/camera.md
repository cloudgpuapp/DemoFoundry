# Camera

The UI is code, so every subject's box is known. Shots are **computed** from those boxes with `lens.frame`, never tuned by eye. This is what a screen recording cannot do, and it is how centring, legibility and no-crop are guaranteed instead of hoped for.

## Frame

```python
SHOT = {
    'cards': lens.frame([ui.col_rect(COLS, i) for i in range(3)], RULES, text=ui.TEXT_BODY, fill=.9),
    'pal':   lens.frame(PAL_BOX, RULES, layers=[(PAL_BOX, 70)], text=15.5, fill=.74),
    'move':  lens.frame([...], RULES, within=(120, 60, 1680, 800)),   # leave the bottom band for a toast
}
```

- **Subject**: the boxes the viewer must see whole. Include a panel with its node.
- **`text`**: the smallest text the viewer must read in the subject. `frame` raises if it would be under `RULES.min_text` on screen; then frame less, never lower the rule.
- **`fill`**: how much of the area the subject takes. 0.8–0.95 for an action; lower when context matters.
- **`within`**: frame into part of the screen, e.g. under a headline or above a toast. Composition is a rectangle, not a guess.
- **`layers`**: boxes at a depth (lifted, exploded, an overlay at `z`). The fit uses their projection.
- **`rx`, `ry`**: tilt and turn. Tilted shots are for the opening, closing and concept beats; a shot where the cursor works is frontal.

The neighbours of a framed subject often show at the edges. Step them back (opacity) instead of widening the shot.

## Move

- `rig.move(t, d, SHOT[...])` with a reason in the comment: the subject changed, or it was too small to read. Never to fill time.
- Moves never overlap; `Rig` raises. The cursor works only on a still camera; `Rig.scr` raises while moving. Fix the timing, not the check.
- A held frame may stay still or push in slowly with `rig.drift`; decide per shot. Drift suits a hold where nothing on screen changes and the line runs long; stay still when the subject is acting, when the viewer must read, or when drift would only fill time. Never stack drift on every hold, and never during cursor work.
- While the subject performs (a card flies, a reveal plays), the camera does not move.
- Few long moves beat many short ones: 0.9–1.4 s, `power3.inOut`.

## Depth

The rig is real 3D: `#es-cam` → `#es-orbit` (tilt, turn, zoom) → `#es-world` → layers with `translateZ`. `lens.project` gives where any world point lands on screen, matching Chrome to 0.1 px. Use it for labels, pins and cursor targets in any shot.

A layer under `overflow: hidden` or a `filter` flattens its 3D. Apply a blur only while the board is flat behind an overlay, and set `filter: none` after.
