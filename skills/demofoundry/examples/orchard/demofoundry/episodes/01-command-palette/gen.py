"""Orchard 01 · Command palette. Edit this, never the generated HTML.

  demofoundry gen <skills>/demofoundry/examples/orchard/demofoundry/episodes/01-command-palette

Selling point 1 in kit/PRODUCT.md: move any card without the mouse. Teaching
order: the problem (dragging by hand), why the palette, the two steps, what you
get, what happens next. The opening, closing, look and board come from the
product's series (kit/series.py); this file only writes the selling point. Every
event hangs on a narration word; every shot is computed from the components' boxes.
"""
import os

from demofoundry import cues, fx, hf, lens, look, polish, recipes, sfx, stage, studio

ROOT = os.path.dirname(os.path.abspath(__file__))
S = studio.Studio(ROOT)
ui = S.ui()
SE = S.kit_module('series.py')
KIT = S.sync_kit()
w = cues.Cues(ROOT, 'voice/final')            # w('sec1', 'card') = global time of that word
TOTAL = w.total
F = SE.Series(S)                                # this format's layout, rules and shared shots
COLS, RULES = SE.BOARD, F.rules

# ───────────────────────── world ─────────────────────────
HOT = (1, 0)                                    # ORC-142, the card the film moves
HOT_CARD = COLS[1].cards[0]
SRC = ui.card_rect(COLS, *HOT)
DST = ui.slot_rect(COLS, 2, 0, lines=HOT_CARD.lines)
SHIFT = ui.card_h(HOT_CARD.lines) + ui.CARD_GAP
PAL = (ui.WIN_W / 2 - ui.PAL_W / 2, 150)
ROWS = [('move', 'Move to…', 'M'), ('assign', 'Assign to…', 'A'), ('label', 'Add label…', 'L'),
        ('date', 'Set due date…', 'D'), ('priority', 'Change priority…', 'P')]
ALT = [('move', '<mark>Move to</mark> In <mark>review</mark>', '↵'),
       ('assign', '<mark>Move to</mark> In <mark>review</mark> and ask for a review', '')]
TYPED = 'move to review'
PAL_BOX = (*PAL, ui.PAL_W, ui.palette_h(len(ROWS)))
Z_PAL = 70

SHOT = {
    # as much of the board as still reads at card-title size
    'cards': lens.fit([[ui.col_rect(COLS, i) for i in range(3)], [ui.col_rect(COLS, i) for i in (1, 2)], ui.col_rect(COLS, 1)],
                      RULES, text=ui.TEXT_BODY, fill=.9)[0],
    'pal': lens.fit([dict(subject=PAL_BOX, fill=.74), dict(subject=PAL_BOX, fill=.98)], RULES,
                    layers=[(PAL_BOX, Z_PAL)], text=15.5)[0],
    # the top bar around Search ⌘K: where the palette lives, read at its own text size
    'search': lens.frame((ui.SEARCH[0] - 260, 0, ui.SEARCH[2] + 420, ui.TOP_H + 170), RULES, text=13.5, fill=.8),
    'move': lens.frame([ui.col_rect(COLS, 1), ui.col_rect(COLS, 2, extra=SHIFT), (DST[0] + DST[2], DST[1], 96, DST[3])], RULES, text=ui.TEXT_BODY,
                       fill=.92, within=F.above_toast),
}

tl = hf.Timeline()
snd = sfx.Sound()                               # interface sound, cued with the picture
rig = lens.Rig(tl, F.shots['open0'], RULES)
rig.init_state()
cur = stage.Cursor(tl, rig, size=S.theme.cursor_size)
cur.init_state()
tl.init('#es-ghost', '{z: 30}')                 # depth set by GSAP, which also moves it
tl.init('.es-pin', '{z: 20}')

WORLD = [
    SE.glow(),
    ui.window('w', 0, 0, COLS, skip={HOT}, counts2={1: 2, 2: 3}),
    SE.dim_layer(40),
    f'<div class="es-layer" id="es-hot" data-layout-allow-overlap="" style="left:{SRC[0]}px;top:{SRC[1]}px">{ui.card("hot", HOT_CARD, 0, 0)}</div>',
    f'<div class="es-layer" id="es-pal" data-layout-allow-overlap="" data-layout-allow-occlusion="" style="left:0;top:0;transform:translateZ({Z_PAL}px)">'
    + ui.palette('pal', *PAL, ROWS, typed_html='<span class="pt-car" id="pt-caret0"></span>' + fx.typing_html(TYPED, 'pt'),
                 ctx='ORC-142', alt=ALT) + '</div>',
]
WORLD += [   # the problem beat: a ghost of the card dragged by hand to a dashed target slot
    f'<div class="es-layer" id="es-slot" data-layout-allow-overlap="" style="left:{DST[0]}px;top:{DST[1]}px;width:{DST[2]}px;height:{DST[3]}px;transform:translateZ(4px)"></div>',
    f'<div class="es-layer" id="es-ghost" data-layout-allow-overlap="" style="left:{SRC[0]}px;top:{SRC[1]}px">{ui.card("ghost", HOT_CARD, 0, 0)}</div>',
]
GRAB = (SRC[0] + SRC[2] * .5, SRC[1] + SRC[3] * .42)                   # where the cursor holds the card
for name, who, x, y in (('Maya', 'MK', DST[0] + DST[2] + 10, DST[1] + DST[3] - 40),
                        ('Alex', 'AL', DST[0] + DST[2] + 10, DST[1] + 4)):   # teammates who see it land, beside the card
    WORLD.append(f'<div class="es-layer es-pin" id="pin-{who}" data-layout-allow-overlap="" data-layout-allow-occlusion="" style="left:{x}px;top:{y}px">'
                 f'<svg viewBox="0 0 20 20"><path d="M3 2l14 7-6 2-2 6z" fill="{ui.PEOPLE[who]}" stroke="#fff" stroke-width="1.6"/></svg>'
                 f'<span style="background:{ui.PEOPLE[who]}">{name}</span></div>')
OVER = [stage.cursor_svg(S.theme).replace('id="es-cur"', 'id="es-cur" data-layout-allow-overflow=""'),
        look.keys('kk', ['⌘', 'K'], S.canvas), look.keys('ke', ['↵'], S.canvas),
        '<div class="or-toast" id="toast" data-layout-allow-overlap=""><i></i><span><b>ORC-142</b> moved to <u>In review</u> · synced to 6 people</span></div>']
tl.init('#toast', '{xPercent: -50, scale: 2.3, transformOrigin: "50% 100%"}')       # 13.5px text reads at about 31px
for sel in ('#es-pal', '#es-dim', '#toast', '#pin-MK', '#pin-AL', '#w-n1b', '#w-n2b', '#pt-caret0', '#es-slot', '#es-ghost'):
    tl.init(sel, '{autoAlpha: 0}')
fx.typing_init(tl, len(TYPED), 'pt')

# ───────────────────────── opening (series) + the problem ─────────────────────────
OVER.insert(0, F.opening(tl, rig, 'Move a card without the mouse.', 6, ['mouse.'],
                          title_at=w('sec0', 'On'), title_out_at=w('sec0', 'finding') - 0.1, extra=['es-hot']))
t = F.go_to(rig, 3.45, SHOT['cards'])                                   # reason: come close enough to see a hand drag a card
t_find = w.event('sec0', 'finding', 'the card rings')
tl.js(f'// "finding" {t_find}: the card the viewer would have to hunt for')
tl.fromto('#hot', '{boxShadow: "0 0 0 0px rgba(91,91,214,.0)"}', '{boxShadow: "0 0 0 3px rgba(91,91,214,.9)", duration: .35, ease: "power2.out", yoyo: true, repeat: 1}', t_find)
t_grab = w.event('sec0', 'grabbing', 'the cursor grabs the card')                                          # the opening's drift has landed by now
cur.enter(t, *GRAB, d=0.3)                                             # the camera is still from here
t_grab = max(t_grab, t + 0.32)
cur.press(t_grab)
snd.at(t_grab, 'click', 0.5)
tl.set('#es-ghost', '{autoAlpha: .92}', t_grab)
tl.to('#hot', '{opacity: .35, duration: .2}', t_grab)                    # the card's place, left behind
tl.to('#es-ghost', '{rotation: -2, duration: .25, ease: "power2.out"}', t_grab)
t_room = w.event('sec0', 'dropping', 'In review opens a gap and a dashed slot', lead=-0.2)
tl.to('#es-slot', '{autoAlpha: 1, duration: .3}', t_room)
for k in range(len(COLS[2].cards)):                                    # In review opens a gap under the hand
    tl.to(f'#w-c2-{k}', f'{{y: {SHIFT}, duration: .4, ease: "power3.out"}}', t_room + (len(COLS[2].cards) - 1 - k) * 0.04)   # bottom card first
tl.to('#w-colbg2', f'{{height: "+={SHIFT}", duration: .4, ease: "power3.out"}}', t_room)
t_drag, t_drop = t_grab + 0.25, w.event('sec0', 'spot', 'the ghost settles in the slot', lead=-0.05)
dx, dy = DST[0] - SRC[0], DST[1] - SRC[1]
cur.to(t_drag, GRAB[0] + dx * .55, GRAB[1] + dy - 26, (t_drop - t_drag) * .6, ease='power1.inOut')     # a hand finding the spot:
cur.to(t_drag + (t_drop - t_drag) * .6, GRAB[0] + dx, GRAB[1] + dy, (t_drop - t_drag) * .4, ease='power2.out')   # overshoot, then settle
tl.to('#es-ghost', f'{{x: {dx * .55}, y: {dy - 26}, duration: {round((t_drop - t_drag) * .6, 3)}, ease: "power1.inOut"}}', t_drag)
tl.to('#es-ghost', f'{{x: {dx}, y: {dy}, rotation: 0, duration: {round((t_drop - t_drag) * .4, 3)}, ease: "power2.out"}}', round(t_drag + (t_drop - t_drag) * .6, 3))
cur.release(t_drop)
cur.exit(t_drop + 0.35)
t_clear = w.end['sec0'] + 0.15
tl.to('#es-ghost', '{autoAlpha: 0, duration: .35, ease: "power2.in"}', t_clear)     # not the way: undo the hand drag
tl.to('#es-slot', '{autoAlpha: 0, duration: .35}', t_clear)
for k in range(len(COLS[2].cards)):                                    # and closes it again
    tl.to(f'#w-c2-{k}', '{y: 0, duration: .4, ease: "power3.inOut"}', t_clear + 0.05)
tl.to('#w-colbg2', f'{{height: "-={SHIFT}", duration: .4, ease: "power3.inOut"}}', t_clear + 0.05)
tl.to('#hot', '{opacity: 1, duration: .3}', t_clear)
tl.set('#hot', '{clearProps: "boxShadow,opacity"}', t_clear + 0.32)     # hand the card's look back to its classes

# ───────────────────────── "The command palette moves it by name instead. Select the card, and press Command K." ─────────────────────────
t = F.go_to(rig, w('sec1', 'command') - 0.1, SHOT['search'])           # reason: show where the palette lives
t_pal = w.event('sec1', 'palette', 'Search ⌘K lights')
tl.js(f'// "palette" {t_pal}: Search ⌘K in the top bar is the palette')
tl.fromto('#w-search', '{boxShadow: "0 0 0 0px rgba(91,91,214,0)"}', '{boxShadow: "0 0 0 3px rgba(91,91,214,.85)", borderColor: "#5b5bd6", duration: .35, ease: "power2.out"}', t_pal)
tl.fromto('#w-search .or-kbd', '{scale: 1}', '{scale: 1.25, duration: .2, ease: "power2.out", yoyo: true, repeat: 1}', t_pal + 0.3)
snd.at(t_pal + 0.3, 'tick', 0.35)
tl.to('#w-search', '{boxShadow: "0 0 0 0px rgba(91,91,214,0)", borderColor: "#e6e6ea", duration: .4}', w('sec1', 'instead.') + 0.4)
t = F.go_to(rig, w('sec1', 'instead.') + 0.3, SHOT['cards'])              # reason: back to the card the steps act on
t_card = w.event('sec1', 'card', 'ORC-142 selected')
tl.js(f'// "card" {t_card}: ORC-142 selected')
tl.set('#hot', '{className: "or-card or-ui is-hot"}', t_card)
snd.at(t_card, 'click', 0.35)
tl.to('#es-hot', '{z: 24, duration: .35, ease: "power2.out"}', t_card)
t_kk = w.event('sec1', 'Command', '⌘ K caps', lead=-0.12)
look.keys_press(tl, 'kk', 2, t_kk, hold=0.3)        # the caps leave as the palette opens
snd.at(t_kk + 0.3, 'key'); snd.at(t_kk + 0.35, 'key')
t_open = w.event('sec1', 'K.', 'the palette opens', lead=0.08)

# ───────────────────────── palette: type "move to review", Enter ─────────────────────────
tl.js(f'// palette opens on "K" {t_open}')
tl.fromto('#pal', '{scale: .955, y: 14, transformOrigin: "50% 0%"}', '{scale: 1, y: 0, duration: .42, ease: "expo.out"}', t_open)
tl.to('#es-pal', '{autoAlpha: 1, duration: .16, ease: "power1.out"}', t_open)
snd.at(t_open, 'pop')
tl.to('#es-hot', '{z: 0, duration: .3, ease: "power2.inOut"}', t_open)
t = F.open_over(tl, rig, t_open, SHOT['pal'])                           # reason: the palette is the subject now
tl.show('#pt-caret0', t)
t_type0, t_type1 = w.event('sec2', 'move', 'typing starts', lead=-0.12), w('sec2', 'review') + 0.32
tl.set('#pal-ph', '{display: "none"}', t_type0)
fx.typing(tl, len(TYPED), t_type0, t_type1, 'pt')
for i, ch in enumerate(TYPED):                                          # one soft key per character
    if ch != ' ':
        snd.at(t_type0 + (t_type1 - t_type0) * i / (len(TYPED) - 1), 'key', 0.22)
t_filter = t_type0 + (t_type1 - t_type0) * 4 / (len(TYPED) - 1)          # after "move"
tl.to('#pal-r', '{autoAlpha: 0, duration: .12}', t_filter)
tl.to('#pal-a', '{autoAlpha: 1, duration: .16}', t_filter + 0.06)
tl.to('#pal-rows', f'{{height: {len(ALT) * ui.ROW_H + 10}, duration: .32, ease: "power3.out"}}', t_filter + 0.04)
t_enter = w.event('sec2', 'Enter', '↵ pressed, the palette closes')
look.keys_press(tl, 'ke', 1, t_enter - 0.12, hold=0.45)
snd.at(t_enter + 0.18, 'key', 0.6)
tl.to('#pal-sel', '{backgroundColor: "#dcdcfb", duration: .1}', t_enter + 0.12)
t_close = t_enter + 0.32
tl.to('#pal', '{scale: .97, duration: .2, ease: "power2.in", transformOrigin: "50% 0%"}', t_close)
tl.to('#es-pal', '{autoAlpha: 0, duration: .2, ease: "power2.in"}', t_close)

# ───────────────────────── the card moves itself ─────────────────────────
t = F.close_back(tl, rig, t_close, SHOT['move'])                        # reason: frame where it leaves and where it lands
for sel in ('#w-col0', '#w-col3', '#w-head'):                           # neighbours step back so the two columns read
    tl.to(sel, '{opacity: .28, duration: .6, ease: "power2.inOut"}', t_close + 0.2)
    tl.to(sel, '{opacity: 1, duration: .8, ease: "power2.inOut"}', w.end['sec4'] + 0.8)
t_lift, t_fly = w('sec3', 'card') - 0.1, w.event('sec3', 'moves', 'the card flies to In review')
tl.js(f'// lift {t_lift} → fly on "moves" {t_fly}')
t_land, _ = recipes.move_card(tl, '#es-hot', '#hot', t_lift, t_fly, DST[0] - SRC[0], DST[1] - SRC[1], ring='#5b5bd6')
snd.at(t_fly, 'whoosh')
for k in range(len(COLS[2].cards)):                                    # In review makes room
    tl.to(f'#w-c2-{k}', f'{{y: {SHIFT}, duration: .5, ease: "power3.inOut"}}', t_fly + 0.18 + (len(COLS[2].cards) - 1 - k) * 0.04)   # bottom card first
for k in range(1, len(COLS[1].cards)):                                 # In progress closes the gap
    tl.to(f'#w-c1-{k}', f'{{y: {-SHIFT}, duration: .5, ease: "power3.inOut"}}', t_fly + 0.3 + k * 0.04)
tl.to('#w-colbg1', f'{{height: "-={SHIFT}", duration: .5, ease: "power3.inOut"}}', t_fly + 0.3)
tl.to('#w-colbg2', f'{{height: "+={SHIFT}", duration: .5, ease: "power3.inOut"}}', t_fly + 0.18)
snd.at(t_land - 0.03, 'tick')
for a, b in (('#w-n1', '#w-n1b'), ('#w-n2', '#w-n2b')):
    tl.set(a, '{autoAlpha: 0}', t_land); tl.set(b, '{autoAlpha: 1}', t_land)
tl.js('// sec3 "room": In review has made room, In progress closed the gap')
t_ring = w.event('sec3', 'room', 'the ring on the landed card')
tl.fromto('#hot', '{boxShadow: "0 0 0 2px rgba(91,91,214,1), 0 0 0 0 rgba(91,91,214,.45)"}',
          '{boxShadow: "0 0 0 1px rgba(23,23,28,.07), 0 0 0 16px rgba(91,91,214,0)", duration: .9, ease: "power2.out"}', t_ring)   # one ring, the one glint of the film

# ───────────────────────── "Everyone on the sprint sees it land, so the reviewer can start right away." ─────────────────────────
t_sees = w.event('sec4', 'Everyone', 'teammates\' cursors appear')
for i, who in enumerate(('MK', 'AL')):
    tl.fromto(f'#pin-{who}', '{autoAlpha: 0, x: 14, scale: .8}', '{autoAlpha: 1, x: 0, scale: 1, duration: .4, ease: "back.out(1.8)"}', t_sees - 0.15 + i * 0.16)
    snd.at(t_sees - 0.15 + i * 0.16, 'pop', 0.3 - i * 0.08)
t_toast = w.event('sec4', 'land', 'the toast')
tl.fromto('#toast', '{autoAlpha: 0, y: 24}', '{autoAlpha: 1, y: 0, duration: .45, ease: "expo.out"}', t_toast)
snd.at(t_toast, 'chime', 0.5)
t_rev = w.event('sec4', 'reviewer', 'Alex\'s cursor pulses')
tl.to('#pin-AL', '{scale: 1.18, duration: .22, ease: "power2.out", yoyo: true, repeat: 1}', t_rev)   # Alex is the reviewer
t_out = w.end['sec4'] + 0.9                                             # the result holds a second before the pull-back
for who in ('MK', 'AL'):
    tl.to(f'#pin-{who}', '{autoAlpha: 0, duration: .3}', t_out - 0.1)
tl.to('#toast', f'{{autoAlpha: 0, y: 12, duration: {polish.exit_duration(.45)}, ease: "{polish.ROLE["exit"]}"}}', t_out)

# ───────────────────────── closing (series) ─────────────────────────
OVER.append(F.closing(tl, rig, t_out, w('sec5', 'Orchard'), w('sec5', 'Plan'), TOTAL))

STYLE = '''
      #es-slot{border:2.5px dashed rgba(91,91,214,.85);border-radius:10px;background:rgba(91,91,214,.06)}
      .pt-car{display:inline-block;width:2px;height:22px;margin-right:-2px;background:#5b5bd6;vertical-align:-4px}
      .es-pin{display:flex;align-items:flex-start;gap:2px}
      .es-pin svg{width:22px;height:22px;filter:drop-shadow(0 2px 3px rgba(0,0,0,.25))}
      .es-pin span{margin-top:14px;padding:4px 9px;border-radius:8px 8px 8px 2px;color:#fff;font:700 13px/1 "DM Sans",sans-serif;box-shadow:0 4px 12px rgba(0,0,0,.2)}
''' + f'      #es-ghost .or-card{{opacity:.9;box-shadow:0 0 0 1px rgba(23,23,28,.08),{polish.soft_shadow(32)}}}\n' + stage.cursor_css(S.theme) + F.toast_css()
w.write_timeline(ROOT)                          # for df audit: the cues in SCRIPT.md against these events
F.write('command-palette', TOTAL, rig, tl, ''.join(WORLD), ''.join(OVER), STYLE, w.clips(), KIT, snd)
print(f'✓ generated: 01-story ({len(tl.T)} timeline lines) · index.html  total={TOTAL}')
