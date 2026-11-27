# Opening, closing and cover

These are designed for this product and kept in its kit, so later episodes reuse or vary them. The engine ships none, and there is no default to fall back on.

On the first episode the kit has no `series.py` yet. Design the opening and closing there (as `opening(...)` and `closing(...)`, see Orchard's), then stop at the `look` checkpoint in review mode. In auto mode decide and tell the user what you chose. Episodes load it with `S.kit_module('series.py')`.

## Design

- Build from the product: its real components, colours, type and motion. An intro that could open any product has failed.
- Prefer UI assembly: parts of the real interface fly in and lock together, ending on the first shot of the episode so there is no cut.
- Intro under about 4 s, and tied to the narration's first words through cues. End card about 4 s, holding at least 1.5 s after the last word.
- One idea each. No star fields, lens flares or stock transitions unless the product's look calls for them.
- Cover: `kit/cover/template.html`, 1920×1080, `{{KEY}}` placeholders filled from `publish.json`. Use a real frame of the product, never an illustration of it.
