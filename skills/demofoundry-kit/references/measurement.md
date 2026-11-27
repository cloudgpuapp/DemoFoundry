# Measuring screenshots

Each rule here comes from a real mistake, where a number was wrong or a checker falsely passed.

Measure, do not look: eyes cannot tell 0.2 px or close greys apart, and JSON is far cheaper than images in context. But JSON holds only what you thought to measure, so find problems with side by side and diff, then turn each one into a metric.

```bash
df refprofile --all "demofoundry/kit/evidence/*/screenshots/*.png" --out demofoundry/kit/evidence/ref-profile.json
```

Read the JSON, not the images. `mode` and `content` first: `card/flat` is fully trustworthy, `card/media` has unusable fill, `crop` has no card. If `fill_note` appears, the top strip colour is the real one. `bands` catch bright text; dark content is in `blocks`. Light UIs need their own `--threshold`. For anything else write a one-off numpy script.

## Basics

| Item | Do | Why |
| --- | --- | --- |
| Resolution | Measure raw 2x pixels, halve last | Halving first loses half the precision |
| Card edge | Row and column median luminance, crossing the midpoint, interpolated | Canvas dots can be brighter than the card |
| Colour | Median of an area, never one pixel; note where | Antialiasing shifts single pixels |
| Border | `outline` with negative offset | `border` shifts inner coordinates |
| Percentages | First confirm which container they refer to | One error came to 7 px |

## Text

Measure four things; each one missed has caused a wrong result.

| Item | Page helper |
| --- | --- |
| Size: ink height, solve for font size | `INK(scope, sel, txt).capH` |
| Weight: sub-pixel stem width, sweep weights | `STEM(scope, sel, txt)` |
| Spacing: multi-line ink widths | `INKW(scope, sel, txt)` |
| Breaks: compare each line | `WRAP(scope, sel, lines)` |

- Ink is not the line box. `INK` converts between them.
- Confirm the font first with `getComputedStyle(el).fontFamily`.
- Weight does not change with scale; size does. Different weights from two shots means a measuring problem.
- Sample text must match the reference word for word.

## Hard images

| Case | Do |
| --- | --- |
| Media fills the card | Geometry is usable; take fill and border from another shot |
| Tight crop | Locate the target by hand |
| Selection or several elements | Locate by a unique feature |
| Different scales across shots | Use ratios; trust them only under 2% spread across shots |
| Periodic pattern | Do not force it; use the nominal value, marked unverified |
| Two methods disagree | Keep a visible failing row. Tuning it away disguises an evidence problem |

`solve('<id>')` in the console inverts knobs for you. Order: font size, letter spacing, position. A typical component takes about three rounds.

## Traps that fake a pass

| Trap | Symptom | Do |
| --- | --- | --- |
| Stylesheet cached in memory | CSS changed, page did not | Pages link each file with a timestamp; use `df serve` |
| Read error skipped | Error row, header says passed | The template counts it as failed |
| Webfont not ready | All text values wrong | The template waits for fonts |
| Hidden tab | Empty table | Bring the tab to the front |
| Scene state leaked in | Invisible or fixed-size by default | Gallery shows it |
| Base rule changed | Derived state loses a property | Search selectors that depend on it |
| Fingerprints from different sessions | False differences | Before and after in one session |
| Unit typo | `font-weight:275px` ignored, sweep does nothing | Use `unit:''` for unitless |
| Alignment halved twice | Diff shows layers apart, table passes | `refprofile` lengths are already logical px |

## What measuring cannot tell

What a thing is and when it appears comes from a person or a recording. A port measured as a half circle was built as a full one because the table checked its reach and not its aspect ratio. One remark fixed it. Then add the metric.
