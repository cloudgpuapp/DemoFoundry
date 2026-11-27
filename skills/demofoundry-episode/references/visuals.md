# Visuals

`gen.py` writes the picture. Start from a finished one, not a blank: read both Orchard episodes in `<skills>/demofoundry/examples/orchard/demofoundry/episodes/` before writing. They are short and every line is real.

```bash
df gen <episode>
npx hyperframes@latest snapshot <episode> --at 2,6,9,13 --no-end --describe false -o <scratch>
df check <episode>
```

Look at the contact sheet after every change. A picture is judged by looking at frames, never by reading the code.

## Shape of a `gen.py`

1. **Load the kit.** `ui = S.ui()` for components, `SE = S.kit_module('series.py')` for the product's series: look, framing rules, board, opening, closing, `write`. The episode never redefines what the series owns.
2. **Times come from words.** `w('sec2', 'Enter')` is the global time of that word. Never type a second: a new take must stay in sync.
3. **The world comes from geometry.** Every box comes from the kit: `ui.card_rect(...)`, `ui.col_rect(...)`, `ui.palette_h(...)`. Nothing is measured off a screenshot.
4. **Shots are computed.** `lens.frame(boxes, RULES, text=..., layers=..., within=...)`; see [camera.md](camera.md).
5. **Opening → selling point → closing.** `SE.opening(...)`, then the beats this episode is about, then `SE.closing(...)`, then `SE.write(...)`.

## Stage

The stage is what surrounds the product: background, light, type, transitions. It serves the UI, never competes with it.

- **Write the LOOK first**, at the top of `series.py`: one comment block with every value in it, taken from the product's tokens (kit CSS, source, Figma variables, or `npx hyperframes capture <url>` for a live product's colours and fonts): stage colours and lights, the UI's own ground, ink and accent, type for headline, name and tagline (size, weight, tracking), the reading floor. Orchard's is the example. A look that cannot be written as numbers is being made with effects.
- Derive it from the product: its ground colour, accent and type. A dark-chromed app sits well on a near-black stage with one soft glow in its accent; a white document app may want a pale stage.
- Add nothing the product's own look would not wear. A saturated gradient, neon glow or tilted 3D floor that the product lacks reads as a template and pulls the eye off the subject.
- Depth, light and motion exist to direct attention: dim what is not the subject, light what is, move the camera to where the next action happens.
- The series sets the stage once, at the first episode's `look` checkpoint, and every episode reuses it.

Video facts the engine checks when it writes the look (`look.lint`, printed by `df gen`): a light that adds fewer than 8 brightness levels over the ground disappears or bands after compression (raise it to an atmosphere of 15–25 % or drop it); a gradient ground needs a little grain. The ground is always radial: a full-screen linear gradient on a dark ground bands in H.264.

| Competes with the product | Serves it |
| --- | --- |
| Blue-purple gradient behind a neutral canvas app | The app's own canvas tone, a shade darker at the edges |
| Every panel of the app on screen, untouched | Only the panel in use, the rest dimmed or framed out |
| A glow behind the whole window for the whole film | Light that follows the subject and fades when it is done |

## Recipes

Moves that recur are written once, tuned, and called: `from demofoundry import recipes`. Use a recipe before writing tweens by hand; hand-written versions of the same move lose the tuning and drift from film to film.

| Recipe | For | Call |
| --- | --- | --- |
| `move_card` | A card, row or node that travels to a real slot: lift, an arc through depth, seat with a press | `recipes.move_card(tl, '#es-hot', '#hot', t_lift, t_fly, dx, dy, ring='#5b5bd6')` |
| `lift` / `land` | The same when something else drives the travel (a cursor drag) | `recipes.lift(...)` on the press, `recipes.land(...)` on the drop |
| `accelerating` | Many things arriving: cue times whose gaps shrink, so they pour in rather than tick | `for p, t in zip(parts, recipes.accelerating(len(parts), start))` |
| `anticipate` | A pull-back before one big move per paragraph, sized to be seen on screen | `recipes.anticipate(tl, sel, t, dx=-30)` |
| `seam_html` + `land(seam=...)` | The visual click as something seats: a feathered line along its bottom edge | put `recipes.seam_html('seam', w)` in the card's layer |

Orchard shows each: `move_card` in episode 1, `lift`/`land` under a cursor drag in episode 2, `accelerating` in the series opening. Rules the recipes already follow, so a hand-written move must too: the destination is a real slot in the layout, never a spot floating above it; the column makes room before the card lands; only the protagonist gets light.

## Finish

Choose eases by what the motion does: `polish.ROLE['enter']` for arrivals (long deceleration), `['move']` for camera and position moves, `['exit']` for departures, which also run shorter: `polish.exit_duration(enter_d)`, 40–50% less. Start the next motion part-way through this one (`polish.overlap(start, d)`), not after it ends, and space words or list items with `polish.stagger`. Every element on one `power2.out` 0.5 s is the clearest sign of a generated film. For finer choices use `polish.EASE` (snappy, out, smooth, swift, exit, anticip, overshoot) instead of picking a new ease per beat, and `polish.soft_shadow(elevation)` for anything that lifts or lands (0 flat, 4 resting, 16 hovering, 48 in flight). These are tuned values; a film that mixes ten hand-picked eases reads as unsteady.

## Beats

- One block per narration line; the comment names the word it hangs on.
- Product states change by class (`tl.set(sel, {className: ...})`) or by swapping two drawn states at one instant. Never two fades a few hundredths apart: that flickers.
- A thing the film moves on its own (a card that flies, a sheet that slides) is drawn outside the window as its own layer, at the same world position, and left out of the window (`skip=`).
- Behind an overlay, push the board back with the series' `board_back` (shade + blur) and bring it back after.
- Keys pressed on a keyboard show as key caps (`look.keys`); a pointer action uses the cursor (`stage.Cursor(tl, rig)`), which resolves world points through the rig. The cursor needs its element in the screen layer (`stage.cursor_svg(S.theme)` in `OVER`) and its style (`stage.cursor_css(S.theme)`): without them it moves invisibly.
- No `onUpdate`, timers or `Math.random`. A derived motion is a real tween, or seeking breaks.
- HyperFrames layout checks read masked or deliberately covered elements as faults. Mark the layer that covers on purpose (`data-layout-allow-overlap`, `data-layout-allow-occlusion`); never hide a real overlap that way. Text deliberately shaded behind an overlay still fails contrast: say so in the report rather than brightening the backdrop.

## Motion blur

HyperFrames can blur fast motion (`data-motion-blur="on"` on a composition's root), but it does not reach DemoFoundry's 3D camera rig: in a test on Orchard (HyperFrames 0.9.102) the renderer used its filter method and found no moving elements, because everything sits under 3D transforms, and asking for the `capture` method fell back to the filter. So leave it off for rig-based films. At 60 fps a card crossing a column moves a few pixels a frame and needs no blur; if a move is fast enough to strobe, shorten its distance or lengthen it rather than adding blur.

## Formats

Make one format: the first in `demofoundry.json` (16:9 unless the user said otherwise). Another format is a deliverable of its own: make it only when the user asks for it.

When they do, add it to `formats` (e.g. `"vertical": [1080, 1920]`) and give the series a layout for it: headline position, toast, framing areas, and captions if it will be watched without sound. `df gen <ep> --format vertical` writes `<ep>/formats/vertical/`, its own HyperFrames project; `df render <ep> --format vertical` renders it. Never branch the story by format:

- Give shots several subjects with `lens.fit([...])`, most context first. A narrow frame then shows less UI, never smaller text.
- Areas are fractions of the canvas (`lens.area`) or come from the series (`F.above_toast`), never pixel rects.

## Sound

Cue interface sound at the moment its picture happens: `snd = sfx.Sound()`, `snd.at(t, 'key' | 'click' | 'pop' | 'whoosh' | 'tick' | 'chime' | 'spark', gain)`, and pass `snd` to the series' `write`. The sounds are synthesised, so they need no licence. Music still needs a licensed track (`demofoundry-audio`); without one there is none.

## Before you call a change done

List the earlier decisions it touches, then recheck the neighbouring shots, the confirmed wording and the sync. A fix that drops an earlier requirement is the commonest rework.
