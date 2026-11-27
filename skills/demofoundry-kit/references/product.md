# Understand the product

Every film rests on this file. A film made without understanding the product shows the steps the recording happened to show, in the order it happened to show them, and cannot say why any of them matter. The user assumes you already know their product. You do not, so find out before building or scripting anything.

The worked example is `<skills>/demofoundry/examples/orchard/demofoundry/kit/PRODUCT.md`. Read it before writing one.

## Look before asking

Read what is already in reach, and ask only for what it does not tell you:

- The product repo you are installed in: README, docs, routes or screens, UI strings, component names, design tokens.
- Anything the user already gave: recordings (speech in them is raw material: `npx hyperframes transcribe <file>`), screenshots, a Figma link, a URL.
- The product's public site or docs, if the user named it.

## Ask for two things

**Sources** show what the product looks like and how it is used. **Capabilities** say what it is for. Ask for both in one message, in plain words, and say what each is for. For example:

> Before I build anything I need to understand the product. Could you send:
>
> 1. **What it looks like and how it is used**: a screen recording of the features you want films about (best), screenshots, a Figma link, or a URL I can open (with a test account, if one is needed).
> 2. **What it is for**: who uses it, the features you want to show, the problem each one solves, and what users do with the result.
>
> I have already read the repo's README and the screen components, so I know the main screens; I am missing who it is for and which features matter most.

Never send a questionnaire. Ask only what is still missing, and say what you already know so the user does not repeat it.

Which source governs what, and how to store it: [evidence.md](evidence.md).

## Write `kit/PRODUCT.md`

Sections, in this order, as in Orchard: one line, who uses it, what they use it for, words, sources, selling points, not understood yet. Write it in the product's own language for the films (English unless the user says otherwise).

**A selling point is one problem a user has, solved by the product.** It is the unit of an episode. A feature that solves two problems is two selling points; three features that together solve one problem are one. Each one has:

| Field | Says |
| --- | --- |
| Problem | What goes wrong or is slow without it, concretely enough to show on screen |
| Why this feature | Why this way of solving it, against how people do it now |
| Path | Every step, with UI text copied exactly, in the order a user takes them |
| Output | What exists afterwards, with its exact UI text. If no source shows the output itself (a file saved, a clipboard, a message sent), read the code that produces it before claiming what it contains |
| Then | What the user does with the result. This is where a film ends |
| Evidence | Where each step and state was seen |
| Missing | What no source shows yet |

The difference between a useful entry and a useless one:

| Field | Useless | Useful |
| --- | --- | --- |
| Problem | "Users want to be more productive." | "A card reaches `In review` and sits there until someone remembers to ask a reviewer." |
| Why this feature | "It is powerful and flexible." | "The rule runs on every move, so nobody has to remember." |
| Path | "Open the palette and run the command." | "Select the card → `⌘K` → type `move to review` → `Move to In review` → `↵`." |
| Output | "The task is done." | "The card is in `In review`; a toast reads 'ORC-142 moved to In review · synced to 6 people'." |
| Then | "Saves time." | "Teammates see the move live, so nobody posts 'moved it' in chat and the reviewer can start." |

The useless versions could describe any product. If an entry could, it is not understood yet.

**Order the selling points** by what a viewer needs first: a later episode may assume an earlier one's gesture, never the other way round.

**Not understood yet** lists what you saw but cannot explain: a sidebar item with no source, a button whose result nothing shows. Keeping it visible is how gaps get asked about instead of guessed.

## Modes

- **Review.** Ask for what is missing. Show the selling points and their order to the user, and change them until the user agrees. Read their corrections closely: they are the product's owner.
- **Auto.** Take everything from the sources. What cannot be read stays under Missing or Not understood yet and goes in the report. Never fill a gap with a plausible guess. If the selling point the user asked for has no path you can show, stop and say what is needed.

In both modes, collecting more sources yourself (a URL, the product running locally) is better than guessing. A paid action, a real account's data, or anything that sends messages needs the user's go-ahead first.

## Keep it current

- An episode's script starts from its selling point here. If the episode finds something new (a step, an exact label, a better "then"), update this file in the same change.
- A product change that alters a path changes this file first, then the kit, then the films that show that path.
