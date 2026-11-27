# Evidence

Organise by feature under `kit/evidence/<lib>/`: one recording often shows several components.

```
README.md        evidence table, UI text word for word, recording state index
recording/       recordings; recording/crops/<component>__<state>-<sec>s.png
screenshots/     <state>__<note>.png
figma/           exports or a recreated HTML page
source/          CSS and tokens taken from product source, naming repo and commit
```

| Evidence | Governs |
| --- | --- |
| Figma, product source | Sizes, spacing, radii, colours, type, original icons |
| Recording | Behaviour, states, order, UI text, states Figma lacks |
| Screenshot, 100% zoom, PNG | Sizes and colours when there is no Figma |

- Screenshots: PNG, 100% product zoom, retina kept, no editing. Crop with some surroundings left in.
- A recording not at 100%: write the ratio ("recording px ÷ 1.345 = 1x") and confirm it at two places at least.
- Separate screen space from canvas space. Panels, menus and popovers keep size when the canvas zooms; node cards do not. A recording during zoom can only measure screen-space things.
- Index recordings with `df recording index <file>`, then fill in `states.md` from the overview, copying text exactly. Crop proof with `df recording crop <file> --t <sec> --name <component>__<state> --change <n>`.
- A state the recording lacks (often the finished state): ask for it. In auto mode, say what you drew it from and mark it in the report.
