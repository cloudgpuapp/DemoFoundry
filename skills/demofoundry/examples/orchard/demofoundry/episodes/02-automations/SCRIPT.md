# Script · automations

## Message

Start from the selling point in `kit/PRODUCT.md`. Its problem, path, output and "then" are the spine of the film.

- Message, in the viewer's words: Reviews start themselves; nobody has to remember to ask.
- Audience, and what they already know: the same product teams; they have seen episode 1, so they know the board and moving a card. Rules and triggers are new to them.
- Angle, the one real task that proves it: make "moved to In review" ask Alex and tell the review channel, then move a real card.
- Story: hook and recall, because the feature removes a wait: the hook shows a card waiting days, the end shows the next card's review asked for in the same second.
- Demo case, and why it shows the feature clearly: ORC-128 waiting in `In review` for the hook; ORC-139 dragged from `In progress` for the proof. The rule's three lines are each one spoken clause, so it fills in as it is said.
- Selling point in `kit/PRODUCT.md`: 2. The board follows up for you

## Narration

Order the rows problem → why this feature → steps → what you get → what you do with it.

36.4 s, 86 words: 2.4 words a second over the film, 2.7–3.7 in speech (Kokoro `af_heart`, speed 1.0).

| Para | Words | Narration | What happens on screen | Why (what the viewer now understands) | Camera (subject, reason) |
| --- | ---: | --- | --- | --- | --- |
| sec0 | 18 | A card lands in In review, and then it waits, until someone remembers to ask for a review. | The board builds under the headline. A "Waiting 1 day" badge appears on ORC-128 on "waits" and ticks to 2 and 3 days on "someone" and "remembers". | Problem: review depends on someone's memory. | Opening drift, then `In progress` and `In review` front-on, leaning in on the waiting card while the days add up. |
| sec1 | 14 | An automation turns that reminder into a rule. Open Automations from the top bar. | On "turns" the "Waiting 3 days" badge becomes a rule chip, "Ask a reviewer, every time"; it leaves on "rule". The cursor clicks `Automations` in the top bar on "Automations"; the `New automation` sheet opens over the board. | Why this feature, and where it lives. | The top bar around `Automations`, then the sheet. |
| sec2 | 18 | When a card moves to In review, assign Alex, and notify the review channel. Then save the rule. | Each chip fills on its word: `Card moves to`, `In review`, `Assign`, `Alex Lee`, `Notify`, `#review`. The toggle turns on and `Save rule` is pressed on "save"; the sheet closes. | The steps: the rule is the sentence you would have said to a teammate. | The sheet, at a size its chips read. |
| sec3 | 13 | Now drag any card into review, and the rule runs on its own. | The cursor drags ORC-139 into `In review`; the column makes room; "Automation ran" pops on "runs". | What you get: an ordinary drag now carries the follow-up. | Both columns, leaving and landing, the toast band free. |
| sec4 | 16 | Alex is asked right away, and the channel hears about it, with no reminder from anyone. | The card's assignee becomes Alex on "asked", with one amber ring; the toast "Alex was asked to review ORC-139 · posted in #review" on "channel"; on "reminder" the card shows "Review asked · just now", the recall of the hook's "3 days". The result holds a second. | What happens next: the reviewer and the team know at once; the wait from the hook is gone. | Same, still. |
| sec5 | 7 | Orchard. Plan at the speed of thought. | Series closing. | The product's name. | Series close shot. |

## Explanatory motion

| Motion | In the product | What we add | Why |
| --- | --- | --- | --- |
| "Waiting N days" badge | Nothing | A badge on the waiting card, ticking up, then morphing into a rule chip | Makes an invisible wait visible; the morph says the rule replaces the reminder |
| "Review asked · just now" | Nothing | A badge on the moved card | Recall: the hook's 3-day wait against no wait |
| Chips filling on words | Chips are picked from menus | Each chip appears filled on its spoken word | The rule reads as the sentence the narration says; the menus would add steps that teach nothing |
| Amber ring on the assigned card | The avatar changes | One ring as it changes | The only glint in the film, on the proof |
| Toast scale | Toast | Shown ×2.3 | Readable at phone size |

## Cues

- `sec0` `waits,` → the waiting badge appears
- `sec1` `turns` → the waiting badge becomes a rule
- `sec1` `Automations` → Automations clicked in the top bar
- `sec2` `moves` → chip fills: WHEN Card moves to
- `sec2` `review,` → chip fills: In review
- `sec2` `assign` → chip fills: THEN Assign
- `sec2` `Alex,` → chip fills: Alex Lee
- `sec2` `notify` → chip fills: AND Notify
- `sec2` `channel.` → chip fills: #review
- `sec2` `save` → the rule switches on and Save rule is pressed
- `sec3` `drag` → the cursor grabs ORC-139
- `sec3` `runs` → Automation ran on the card
- `sec4` `asked` → the card is assigned to Alex
- `sec4` `channel` → the toast: posted in #review
- `sec4` `reminder` → recall: Review asked · just now

## Revisions

| Where | Before | After | Why (who, date) |
| --- | --- | --- | --- |
| All | 24 s, opens on the slogan, the sheet appears without an entry point | 36 s in teaching order; the problem is shown (a card waiting), `Automations` is clicked in the top bar | Teaching order and a real path (user feedback 2026-11-17; `PRODUCT.md` listed the missing entry point) |
| Kit | No way into Automations | `Automations` button in the top bar (`ui.AUTO_BTN`) | The path must be one a user can take |
