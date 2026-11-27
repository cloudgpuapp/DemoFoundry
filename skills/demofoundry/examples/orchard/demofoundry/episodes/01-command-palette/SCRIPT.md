# Script · command-palette

## Message

Start from the selling point in `kit/PRODUCT.md`. Its problem, path, output and "then" are the spine of the film.

- Message, in the viewer's words: Move any card without touching the mouse.
- Audience, and what they already know: product teams who use a sprint board every day; they know cards, columns and dragging, so none of that is explained.
- Angle, the one real task that proves it: send the onboarding card to review the moment it is done.
- Story: hook and fix, because the feature replaces a habit (dragging) the viewer does every day; showing that habit first is what makes the palette feel faster.
- Demo case, and why it shows the feature clearly: ORC-142 in `In progress` to `In review`. One column apart, so the frame holds both ends of the move and every card stays readable; the target column already has cards, so the hand drag has to aim.
- Selling point in `kit/PRODUCT.md`: 1. Move any card without the mouse

## Narration

Order the rows problem → why this feature → steps → what you get → what you do with it.

32.7 s, 77 words: 2.4 words a second over the film, 3.2–3.9 in speech (Kokoro `af_heart`, speed 1.0).

| Para | Words | Narration | What happens on screen | Why (what the viewer now understands) | Camera (subject, reason) |
| --- | ---: | --- | --- | --- | --- |
| sec0 | 20 | On a full board, moving one card means finding it, grabbing it, and dropping it in exactly the right spot. | The board builds under the headline. On "finding" the card rings once. A cursor grabs it on "grabbing"; `In review` opens a gap and a dashed slot on "dropping"; the cursor overshoots and settles on "spot". The ghost and gap then undo. | Problem: the move they make every day takes aim and the mouse. | Opening drift, then the board front-on, close enough to see a hand drag a card. |
| sec1 | 15 | The command palette moves it by name instead. Select the card, and press Command K. | On "palette" the top bar's `Search ⌘K` lights: that is where it lives. Back on the board, the card is selected on "card"; `⌘` `K` caps press on "Command K"; the palette opens on "K". | Why this feature, then the first step: one shortcut, from any screen. | Top bar around `Search ⌘K` (where the palette is), back to the cards (what the steps act on). |
| sec2 | 11 | Type what should happen, like move to review, and press Enter. | `move to review` types letter by letter; the list narrows to `Move to In review`; `↵` presses on "Enter"; the palette closes. | The second step: say the action in words, no menus. | The palette, at a size its rows read. |
| sec3 | 12 | The card moves itself to In review, and the board makes room. | The card lifts on "card", flies on "moves"; `In review` makes room and `In progress` closes the gap; one ring on "room". | What you get: the same result as the drag, without aiming. | Both columns, leaving and landing, with the toast band free. |
| sec4 | 14 | Everyone on the sprint sees it land, so the reviewer can start right away. | Maya's and Alex's cursors appear beside the card on "Everyone"; the toast "ORC-142 moved to In review · synced to 6 people" on "land"; Alex's cursor pulses on "reviewer". The result holds a second. | What you do with it: the move is the hand-off; nobody has to announce it. | Same, still: the result holds. |
| sec5 | 7 | Orchard. Plan at the speed of thought. | Series closing: pull back, name, tagline, fade. | The product's name, tied to the promise. | Series close shot. |

## Explanatory motion

Motion the product does not have, approved with the script. It may fill the middle of a change, never alter a final UI state.

| Motion | In the product | What we add | Why |
| --- | --- | --- | --- |
| Ghost drag and dashed slot | Dragging a card | A ghost card, a slot outline, a gap in the column, then undone | Shows the hand-drag problem without changing the board |
| Ring on the card | Nothing | One ring on "finding", one on "room" | Points at the card the story follows; the second is the only glint in the film |
| Lit `Search ⌘K` | Nothing | Accent outline and a pulse on the badge | Says where the palette lives without a second shortcut |
| Key caps | Keys pressed | `⌘` `K` and `↵` caps on screen | Keyboard actions are invisible in a UI |
| Card lift and flight | The card moves instantly | Lift, arc to the slot, settle | Lets the eye follow the card between columns |
| Teammate cursors, toast scale | Presence cursors, toast | Shown larger than in the product (toast ×2.3) | Readable at phone size |

## Cues

Key words and the events they carry. One line each: `` - `clip` `word` → event ``. `df audit` checks them against the generated timeline.

- `sec0` `finding` → the card rings
- `sec0` `grabbing` → the cursor grabs the card
- `sec0` `dropping` → `In review` opens a gap and a dashed slot
- `sec0` `spot` → the ghost settles in the slot
- `sec1` `palette` → `Search ⌘K` lights
- `sec1` `card` → ORC-142 selected
- `sec1` `Command` → `⌘` `K` caps
- `sec1` `K.` → the palette opens
- `sec2` `move` → typing starts
- `sec2` `Enter` → `↵` pressed, the palette closes
- `sec3` `moves` → the card flies to `In review`
- `sec3` `room` → the ring on the landed card
- `sec4` `Everyone` → teammates' cursors appear
- `sec4` `land` → the toast
- `sec4` `reviewer` → Alex's cursor pulses

## Revisions

| Where | Before | After | Why (who, date) |
| --- | --- | --- | --- |
| All | 22 s, opens on the promise ("at the speed of your keyboard"), Kokoro at 0.92 | 33 s in teaching order: problem, why, steps, result, what next; speed 1.0 | Teaching order and denser narration (user feedback 2026-11-17) |
| sec0 | "…dragging it all the way across." | "…dropping it in exactly the right spot." | The two columns are next to each other: the true friction is aiming, not distance |
| sec1 | Nothing on screen during "The command palette moves it by name instead." | `Search ⌘K` lights in the top bar | `hyperframes check` found 3.25 s with nothing changing |
