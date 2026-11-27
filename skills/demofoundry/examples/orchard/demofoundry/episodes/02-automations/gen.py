"""Orchard 02 · Automations. Edit this, never the generated HTML.

  demofoundry gen <skills>/demofoundry/examples/orchard/demofoundry/episodes/02-automations

Selling point 2 in kit/PRODUCT.md: the board follows up for you. Teaching order:
the problem (a card waiting in review), why a rule, where Automations lives, the
rule said in words, the drag that runs it, and who hears about it. Opening,
closing, look and board come from kit/series.py, the same as every Orchard film.
"""
import os

from demofoundry import cues, hf, lens, look, polish, recipes, sfx, stage, studio

ROOT = os.path.dirname(os.path.abspath(__file__))
S = studio.Studio(ROOT)
ui = S.ui()
SE = S.kit_module('series.py')
KIT = S.sync_kit()
w = cues.Cues(ROOT, 'voice/final')
TOTAL = w.total
F = SE.Series(S)                                # this format's layout, rules and shared shots
COLS, RULES = SE.BOARD, F.rules

# ───────────────────────── world ─────────────────────────
HOT = (1, 1)                                    # ORC-139, the card the viewer drags
HOT_CARD = COLS[1].cards[1]
SRC = ui.card_rect(COLS, *HOT)
DST = ui.slot_rect(COLS, 2, 0, lines=HOT_CARD.lines)
SHIFT = ui.card_h(HOT_CARD.lines) + ui.CARD_GAP
RULE_ROWS = [
    ('WHEN', [('trig', 'Pick a trigger', 'Card moves to'),
              ('stat', 'Pick a status', '<span class="or-ring" style="border-color:#5b5bd6"></span>In review')]),
    ('THEN', [('act1', 'Add an action', 'Assign'),
              ('who', 'Someone', f'{ui.avatar("AL")}Alex Lee')]),
    ('AND', [('act2', 'Add an action', 'Notify'),
             ('chan', 'A channel', '#review')]),
]
AUTO = (ui.WIN_W / 2 - ui.AUTO_W / 2 + 60, 150)          # a centred sheet over the board
AUTO_BOX = (*AUTO, ui.AUTO_W, ui.automation_h(len(RULE_ROWS)))
Z_AUTO = 60
CARD_C = (SRC[0] + SRC[2] * .42, SRC[1] + SRC[3] * .45)    # where the cursor grabs the card
WAIT = ui.card_rect(COLS, 2, 0)                            # ORC-128, already waiting in In review
BTN = ui.AUTO_BTN                                          # Automations, in the top bar
BTN_C = (BTN[0] + BTN[2] * .55, BTN[1] + BTN[3] * .55)

SHOT = {
    'review': lens.frame([ui.col_rect(COLS, 1), ui.col_rect(COLS, 2)], RULES, text=ui.TEXT_BODY, fill=.9),
    'wait': lens.frame([WAIT, ui.col_rect(COLS, 2)], RULES, text=ui.TEXT_BODY, fill=.62),   # lean in on the waiting card
    'button': lens.frame((BTN[0] - 220, 0, BTN[2] + 520, ui.TOP_H + 170), RULES, text=13.5, fill=.8),
    'auto': lens.frame(AUTO_BOX, RULES, layers=[(AUTO_BOX, Z_AUTO)], text=16, fill=.8),
    'move': lens.frame([ui.col_rect(COLS, 1), ui.col_rect(COLS, 2, extra=SHIFT)], RULES, text=ui.TEXT_BODY,
                       fill=.92, within=F.above_toast),
}

tl = hf.Timeline()
snd = sfx.Sound()                               # interface sound, cued with the picture
rig = lens.Rig(tl, F.shots['open0'], RULES)
rig.init_state()
cur = stage.Cursor(tl, rig, size=S.theme.cursor_size)
cur.init_state()

after = ui.Card(HOT_CARD.cid, HOT_CARD.title, HOT_CARD.label, 'AL', HOT_CARD.due, HOT_CARD.pri, HOT_CARD.lines)
WAIT_TXT = ('Waiting 1 day', 'Waiting 2 days', 'Waiting 3 days')
WORLD = [
    SE.glow(),
    ui.window('w', 0, 0, COLS, skip={HOT}, counts2={1: 2, 2: 3}),
    SE.dim_layer(30),
    f'<div class="es-layer" id="es-hot" data-layout-allow-overlap="" style="left:{SRC[0]}px;top:{SRC[1]}px">'
    f'{ui.card("hot", HOT_CARD, 0, 0)}{ui.card("hot2", after, 0, 0)}'
    f'<div style="position:absolute;left:{SRC[2] - 128}px;top:-13px">{ui.badge("ran", "Automation ran")}</div></div>',
    f'<div class="es-layer" id="es-auto" data-layout-allow-overlap="" data-layout-allow-occlusion="" style="left:0;top:0;transform:translateZ({Z_AUTO}px)">'
    + ui.automation('au', *AUTO, RULE_ROWS) + '</div>',
    # the problem beat: how long the card in review has been waiting (explanatory, not product UI)
    f'<div class="es-layer" id="es-wait" data-layout-allow-overlap="" data-layout-allow-occlusion="" style="left:{WAIT[0] + WAIT[2] - 118}px;top:{WAIT[1] - 12}px">'
    + ''.join(f'<span class="es-wait" id="wait{i}">{t}</span>' for i, t in enumerate(WAIT_TXT))
    + '<span class="es-wait es-rule" id="wait-rule"><i class="or-bolt"></i>Ask a reviewer, every time</span></div>',
    # the recall at the end: the next card was asked for at once
    f'<div class="es-layer" id="es-now" data-layout-allow-overlap="" data-layout-allow-occlusion="" style="left:{DST[0] + DST[2] - 172}px;top:{DST[1] - 13}px">'
    '<span class="es-wait es-ok">Review asked · just now</span></div>',
]
OVER = ['<div class="or-toast or-ui" id="toast" data-layout-allow-overlap=""><i></i><span><b>Alex</b> was asked to review <b>ORC-139</b> · posted in <u>#review</u></span></div>',
        stage.cursor_svg(S.theme).replace('id="es-cur"', 'id="es-cur" data-layout-allow-overflow=""')]
tl.init('#toast', '{xPercent: -50, scale: 2.3, transformOrigin: "50% 100%"}')       # 13.5px text reads at about 31px
for sel in ('#es-auto', '#es-dim', '#toast', '#hot2', '#ran', '#w-n1b', '#w-n2b', '#es-wait', '#wait1', '#wait2', '#wait-rule', '#es-now'):
    tl.init(sel, '{autoAlpha: 0}')
tl.init('#es-wait', '{z: 12}'); tl.init('#es-now', '{z: 12}')

# ───────────────────────── opening (series) + the problem ─────────────────────────
OVER.insert(0, F.opening(tl, rig, 'Let the board do the follow-up.', 6, ['follow-up.'],
                          title_at=w('sec0', 'A'), title_out_at=w('sec0', 'waits,') - 0.6, extra=['es-hot']))
t = F.go_to(rig, 3.45, SHOT['review'])                                    # reason: come close to the card that is waiting
t_wait = w.event('sec0', 'waits,', 'the waiting badge appears')
tl.js(f'// "waits" {t_wait}: ORC-128 has been in review a while')
tl.fromto('#es-wait', '{autoAlpha: 0, y: 8}', '{autoAlpha: 1, y: 0, duration: .35, ease: "back.out(2)"}', t_wait)
for i, word in ((1, 'someone'), (2, 'remembers')):                       # the days tick on while nobody acts
    tc = w(f'sec0', word)
    tl.set(f'#wait{i - 1}', '{autoAlpha: 0}', tc); tl.set(f'#wait{i}', '{autoAlpha: 1}', tc)
    snd.at(tc, 'tick', 0.25)
t = F.lean_in(rig, w('sec0', 'remembers') + 0.1, SHOT['wait'])   # reason: lean in while the days add up
t_turn = w.event('sec1', 'turns', 'the waiting badge becomes a rule')
tl.js(f'// "turns" {t_turn}: state morph, the reminder becomes a rule')
tl.to('#wait2', '{autoAlpha: 0, scale: .9, duration: .2, ease: "power2.in"}', t_turn)
tl.fromto('#wait-rule', '{autoAlpha: 0, scale: .8}', '{autoAlpha: 1, scale: 1, duration: .45, ease: "back.out(2)"}', t_turn + 0.15)
snd.at(t_turn + 0.15, 'spark', 0.4)
tl.to('#es-wait', '{autoAlpha: 0, y: -6, duration: .3}', w('sec1', 'rule.') + 0.25)

# ───────────────────────── "An automation turns that reminder into a rule. Open Automations from the top bar." ─────────────────────────
t = F.go_to(rig, w('sec1', 'rule.') + 0.35, SHOT['button'])               # reason: where Automations lives
cur.enter(t, *BTN_C, d=0.3)
t_btn = max(w.event('sec1', 'Automations', 'Automations clicked in the top bar'), t + 0.32)
tl.to('#w-autobtn', '{boxShadow: "0 0 0 3px rgba(247,107,21,.55)", duration: .25}', t_btn - 0.3)
cur.click(t_btn)
snd.at(t_btn, 'click')
t_open = t_btn + 0.35
cur.exit(t_open)
tl.to('#w-autobtn', '{boxShadow: "0 0 0 0px rgba(247,107,21,0)", duration: .3}', t_open)
tl.js(f'// the sheet opens {t_open}')
tl.fromto('#au', '{y: 26, scale: .97, transformOrigin: "50% 0%"}', '{y: 0, scale: 1, duration: .5, ease: "expo.out"}', t_open)
tl.to('#es-auto', '{autoAlpha: 1, duration: .22}', t_open)
snd.at(t_open, 'pop')
t = F.open_over(tl, rig, t_open, SHOT['auto'])                            # reason: the rule is the subject now

# ───────────────────────── the rule fills in as it is said ─────────────────────────
for chip, word, n, what in (('trig', 'moves', 1, 'WHEN Card moves to'), ('stat', 'review,', 1, 'In review'),
                            ('act1', 'assign', 1, 'THEN Assign'), ('who', 'Alex,', 1, 'Alex Lee'),
                            ('act2', 'notify', 1, 'AND Notify'), ('chan', 'channel.', 1, '#review')):
    tc = w.event('sec2', word, f'chip fills: {what}', lead=-0.05, n=n)
    tl.set(f'#au-{chip}-e', '{autoAlpha: 0}', tc)
    tl.fromto(f'#au-{chip}-f', '{autoAlpha: 0, scale: .86}', '{autoAlpha: 1, scale: 1, duration: .38, ease: "back.out(2)"}', tc)
    snd.at(tc, 'click', 0.3)
t_save = w.event('sec2', 'save', 'the rule switches on and Save rule is pressed')
tl.set('#au-on', '{className: "or-toggle is-on"}', t_save - 0.1)
tl.to('#au-save', '{scale: .94, duration: .1, ease: "power2.in"}', t_save + 0.15)
snd.at(t_save + 0.15, 'click')
tl.to('#au-save', '{scale: 1, duration: .2, ease: "power2.out"}', t_save + 0.26)
t_close = w.end['sec2'] + 0.25
tl.to('#au', '{y: 16, scale: .98, duration: .3, ease: "power2.in"}', t_close)
tl.to('#es-auto', '{autoAlpha: 0, duration: .28, ease: "power2.in"}', t_close)

# ───────────────────────── "Now drag any card into review, and the rule runs on its own." ─────────────────────────
t = F.close_back(tl, rig, t_close, SHOT['move'])                             # reason: frame where it leaves and where it lands
for sel in ('#w-col0', '#w-col3', '#w-head'):
    tl.to(sel, '{opacity: .28, duration: .6, ease: "power2.inOut"}', t_close + 0.15)
    tl.to(sel, '{opacity: 1, duration: .8, ease: "power2.inOut"}', w.end['sec4'] + 0.8)
cur.enter(t, *CARD_C, d=0.3)                                               # rises in once the camera is still
t_drag = max(w.event('sec3', 'drag', 'the cursor grabs ORC-139', lead=-0.05), t + 0.32)
tl.js(f'// drag on "drag" {t_drag}')
cur.press(t_drag)
snd.at(t_drag, 'click')
recipes.lift(tl, '#es-hot', '#hot', t_drag, ring='#5b5bd6', d=0.3)       # held by the cursor
dx, dy = DST[0] - SRC[0], DST[1] - SRC[1]
t_go = t_drag + 0.2
d_go = max(0.6, w('sec3', 'review,') + 0.1 - t_go)
cur.to(t_go, CARD_C[0] + dx, CARD_C[1] + dy, d_go, ease='power2.inOut')
snd.at(t_go, 'whoosh', 0.3)
tl.to('#es-hot', f'{{x: {dx}, y: {dy}, duration: {round(d_go, 3)}, ease: "power2.inOut"}}', t_go)
N2 = len(COLS[2].cards)
for k in range(N2):                                                    # In review makes room, the bottom card first
    tl.to(f'#w-c2-{k}', f'{{y: {SHIFT}, duration: .45, ease: "power3.inOut"}}', t_go + 0.25 + (N2 - 1 - k) * 0.04)
tl.to('#w-c1-2', f'{{y: {-SHIFT}, duration: .45, ease: "power3.inOut"}}', t_go + 0.15)
tl.to('#w-colbg1', f'{{height: "-={SHIFT}", duration: .45, ease: "power3.inOut"}}', t_go + 0.15)
tl.to('#w-colbg2', f'{{height: "+={SHIFT}", duration: .45, ease: "power3.inOut"}}', t_go + 0.25)
t_drop = t_go + d_go
cur.release(t_drop)
snd.at(t_drop, 'tick')
recipes.land(tl, '#es-hot', '#hot', t_drop)
for a, b in (('#w-n1', '#w-n1b'), ('#w-n2', '#w-n2b')):
    tl.set(a, '{autoAlpha: 0}', t_drop); tl.set(b, '{autoAlpha: 1}', t_drop)
cur.exit(t_drop + 0.2)
t_run = w.event('sec3', 'runs', 'Automation ran on the card', lead=-0.1)
tl.js(f'// the rule runs on "runs" {t_run}')
tl.fromto('#ran', '{autoAlpha: 0, scale: .6, y: 6}', '{autoAlpha: 1, scale: 1, y: 0, duration: .45, ease: "back.out(2.2)"}', t_run)
snd.at(t_run, 'spark', 0.6)

# ───────────────────────── "Alex is asked right away, and the channel hears about it, with no reminder from anyone." ─────────────────────────
t_ask = w.event('sec4', 'asked', 'the card is assigned to Alex')
tl.to('#hot2', '{autoAlpha: 1, duration: .3}', t_ask)
tl.fromto('#hot2', '{boxShadow: "0 0 0 2px rgba(255,178,36,1), 0 0 0 0 rgba(255,178,36,.5)"}',
          '{boxShadow: "0 0 0 1px rgba(23,23,28,.07), 0 0 0 18px rgba(255,178,36,0)", duration: .9, ease: "power2.out"}', t_ask)   # the one glint
t_chan = w.event('sec4', 'channel', 'the toast: posted in #review')
tl.fromto('#toast', '{autoAlpha: 0, y: 24}', '{autoAlpha: 1, y: 0, duration: .45, ease: "expo.out"}', t_chan)
snd.at(t_chan, 'chime', 0.5)
t_now = w.event('sec4', 'reminder', 'recall: Review asked · just now')
tl.js(f'// "reminder" {t_now}: the hook was 3 days; this one, no wait')
tl.to('#ran', '{autoAlpha: 0, duration: .2}', t_now - 0.1)
tl.fromto('#es-now', '{autoAlpha: 0, y: 8}', '{autoAlpha: 1, y: 0, duration: .4, ease: "back.out(2)"}', t_now)
snd.at(t_now, 'tick', 0.35)
t_out = w.end['sec4'] + 0.9                                                # the result holds a second before the pull-back
tl.to('#es-now', '{autoAlpha: 0, duration: .3}', t_out)
tl.to('#toast', f'{{autoAlpha: 0, y: 12, duration: {polish.exit_duration(.45)}, ease: "{polish.ROLE["exit"]}"}}', t_out)

# ───────────────────────── closing (series) ─────────────────────────
OVER.append(F.closing(tl, rig, t_out, w('sec5', 'Orchard.'), w('sec5', 'Plan'), TOTAL))

STYLE = f'''
{stage.cursor_css(S.theme)}{F.toast_css()}      #hot2{{position:absolute;left:0;top:0}}
      .es-wait{{position:absolute;left:0;top:0;white-space:nowrap;padding:5px 10px;border-radius:999px;background:#fff4e5;color:#a35c00;
        box-shadow:0 0 0 1px rgba(163,92,0,.25),0 6px 14px -6px rgba(163,92,0,.35);font:700 13px/1 "DM Sans",sans-serif}}
      .es-rule{{display:inline-flex;align-items:center;gap:6px;left:-70px;background:#fff;color:#17171c;box-shadow:0 0 0 1px rgba(247,107,21,.45),0 8px 18px -8px rgba(247,107,21,.55)}}
      .es-rule .or-bolt{{width:16px;height:16px;border-radius:5px}} .es-rule .or-bolt::after{{left:5px;top:3px;width:7px;height:10px}}
      .es-ok{{background:#e6f6ee;color:#1d7a4c;box-shadow:0 0 0 1px rgba(29,122,76,.25),0 6px 14px -6px rgba(29,122,76,.35)}}
'''
w.write_timeline(ROOT)                          # for df audit: the cues in SCRIPT.md against these events
F.write('automations', TOTAL, rig, tl, ''.join(WORLD), ''.join(OVER), STYLE, w.clips(), KIT, snd)
print(f'✓ generated: 01-story ({len(tl.T)} timeline lines) · index.html  total={TOTAL}')
