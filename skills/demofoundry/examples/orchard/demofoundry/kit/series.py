"""Orchard's series format: what every Orchard film shares.

Decided once for the product, reused by every episode: the look, the framing
rules, the board the films live on, the opening (the board builds itself in
depth under a headline) and the closing (pull back, product name, tagline,
fade). An episode only writes its selling point in between.

Orchard ships one format, 16:9. Another format would be another entry in
``LAYOUT`` (headline, toast and framing areas for that canvas), never another story.
"""
from demofoundry import hf, io, lens, look, recipes

import importlib.util, os
_spec = importlib.util.spec_from_file_location('orchard_ui', os.path.join(os.path.dirname(__file__), 'ui.py'))
ui = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(ui)

# LOOK, from Orchard's own tokens (kit/css/orchard.css, demofoundry.json theme):
#   stage #0a0a0c -> #1a1a1e radial, one white light 7 % top-left; grain 0.05; vignette 0.55
#   UI as the product draws it: #fbfbfc ground, #17171c ink, accent #5b5bd6 only on what the viewer acts on
#   type DM Sans: headline 92 px / 700 / -0.035 em, name 150 px / 750 / -0.045 em, tagline 46 px / 500
#   reading floor 28 px on screen; toasts shown x2.3 (31 px)
# The stage is a quiet graphite room: Orchard's UI is light and neutral, so the stage stays
# neutral and adds nothing the product would not wear.
LOOK = look.Look(base='#0a0a0c', lift='#1a1a1e', glows=[(28, 16, 1000, '255,255,255', .07)])
ACCENT_RGB = '91,91,214'
TAGLINE = 'Plan at the speed of thought.'
NARRATION_GAIN_DB = 6.5          # Kokoro reads at about -25 LUFS; lifted (then limited at -1 dBTP) the film lands near -16

C = ui.Card
BOARD = [
    ui.Column('Backlog', '#a1a1aa', [C('ORC-160', 'Keyboard shortcuts cheat sheet', 'Docs', 'AL', 'Nov 28', 1),
                                     C('ORC-158', 'Dark mode for embeds', 'Feature', 'JS', 'Dec 2', 2),
                                     C('ORC-155', 'Audit colour contrast', 'Design', 'NV', 'Dec 4', 1)]),
    ui.Column('In progress', '#f5a524', [C('ORC-142', 'Redesign the onboarding checklist', 'Design', 'MK', 'Nov 18', 3, lines=2),
                                         C('ORC-139', 'Rate-limit the public API', 'Infra', 'RT', 'Nov 20', 2),
                                         C('ORC-151', 'Fix flicker when dragging cards', 'Bug', 'JS', 'Nov 19', 3)]),
    ui.Column('In review', '#5b5bd6', [C('ORC-128', 'Export sprint report as PDF', 'Feature', 'AL', 'Nov 17', 2),
                                       C('ORC-133', 'Migration guide for v3', 'Docs', 'MK', 'Nov 21', 1)]),
    ui.Column('Done', '#30a46c', [C('ORC-121', 'Faster search index', 'Infra', 'RT', 'Nov 12', 2),
                                  C('ORC-119', 'New empty states', 'Design', 'NV', 'Nov 11', 1),
                                  C('ORC-117', 'Single sign-on for teams', 'Feature', 'JS', 'Nov 13', 3)]),
]
WIN = ui.win_rect()

# Screen layout per orientation, as fractions of the canvas where it is an area.
LAYOUT = {
    'wide': dict(safe=.07, head_y=104, head_size=92, under=(160 / 1920, 330 / 1080, 1600 / 1920, 760 / 1080),
                 close=(180 / 1920, 430 / 1080, 1560 / 1920, 700 / 1080), above_toast=(120 / 1920, 60 / 1080, 1680 / 1920, 800 / 1080),
                 name_y=150, tag_y=330, toast_from_bottom=172),
}


class Series:
    """The series for one format: framing rules, layout and the shared shots, opening, closing."""

    def __init__(self, studio):
        self.studio = studio
        self.lay = LAYOUT['wide']
        self.rules = lens.Frame(canvas=studio.canvas, min_text=28, safe=self.lay['safe'])
        r = self.rules
        under, close = lens.area(r, *self.lay['under']), lens.area(r, *self.lay['close'])
        self.above_toast = lens.area(r, *self.lay['above_toast'])      # leaves the bottom band for a toast
        self.shots = {
            'open0': lens.frame(WIN, r, rx=40, ry=-12, within=under, fill=.9),
            'open1': lens.frame(WIN, r, rx=30, ry=-8, within=under, fill=.96),
            'close': lens.frame(WIN, r, rx=36, ry=8, within=close, fill=1.0),
        }

    # ── transitions ──
    # Every change of view has a cause on screen, and an Orchard film uses only these five:
    #   opening    the board assembles in depth and lands on the first shot     (series start)
    #   go_to      the camera travels to where the next action is              (the narration names it)
    #   open_over  a click opens a sheet: the board steps back, camera follows (the click)
    #   close_back the sheet closes: the board returns, camera to the result   (Enter, Save)
    #   lean_in    a slow push while something accumulates; once a film at most (a wait, a count)
    #   closing    pull back to the whole product for the name                (series end)
    MOVE_D, OVERLAY_D, LEAN_D = 0.8, 0.9, 1.6

    def go_to(self, rig, t, shot):
        """Travel to where the next action happens. Returns when the camera is still."""
        return rig.move(t, self.MOVE_D, shot)

    def open_over(self, tl, rig, t, shot):
        """A click opens a sheet at ``t``: the board steps back and the camera follows the sheet."""
        board_back(tl, t)
        return rig.move(round(t + 0.05, 3), self.OVERLAY_D, shot)

    def close_back(self, tl, rig, t, shot):
        """The sheet closes at ``t``: the board returns and the camera goes to where the result lands."""
        board_back(tl, t, on=False)
        return rig.move(round(t + 0.1, 3), self.OVERLAY_D, shot)

    def lean_in(self, rig, t, shot):
        """A slow push while something builds up. Once a film at most."""
        return rig.move(t, self.LEAN_D, shot, 'power1.inOut')

    def opening(self, tl, rig, headline, n_words, accent, title_at, title_out_at, extra=()):
        """The board builds itself part by part out of depth, under a rising headline.
        ``extra``: more world ids (e.g. a card drawn on its own) that land with the board."""
        parts = ui.part_ids('w', BOARD) + list(extra)
        tl.js('// opening: the board builds itself in depth under the headline')
        cues = recipes.accelerating(len(parts), 0.05, first=0.13, last=0.03)   # parts pour in faster and faster
        for i, (p, t) in enumerate(zip(parts, cues)):
            tl.fromto(f'#{p}', f'{{z: {320 + i * 60}, autoAlpha: 0}}', '{z: 0, autoAlpha: 1, duration: 1.25, ease: "expo.out"}', t)
        tl.fromto('#es-glow', '{autoAlpha: 0, scale: .6}', '{autoAlpha: 1, scale: 1, duration: 2.2, ease: "power2.out"}', 0.0)
        rig.move(0.0, 3.4, self.shots['open1'], 'power2.out')               # reason: a drift that lands the assembly
        look.title_init(tl, 'open-t', n_words)
        look.title_in(tl, 'open-t', n_words, title_at - 0.15, stagger=0.07)
        look.title_out(tl, 'open-t', n_words, title_out_at)
        return look.title('open-t', headline, self.lay['head_y'], size=self.lay['head_size'], accent=accent)

    def closing(self, tl, rig, t, name_at, tag_at, end):
        """Pull back to the whole product, name and tagline rise, the picture fades out."""
        rig.move(t, 1.9, self.shots['close'], 'power3.inOut')               # reason: pull back to the whole product for the name
        rig.drift(t + 1.9, end, k=1.05)                                     # reason: the sign-off pushes in while it holds
        look.title_init(tl, 'close-n', 1); look.title_init(tl, 'close-t', len(TAGLINE.split()))
        look.title_in(tl, 'close-n', 1, name_at - 0.1)
        look.title_in(tl, 'close-t', len(TAGLINE.split()), tag_at - 0.1, stagger=0.05)
        tl.to('#es-glow', '{autoAlpha: .65, duration: 1.5}', t)
        tl.init('#es-fade', '{autoAlpha: 0}')
        tl.to('#es-fade', '{autoAlpha: 1, duration: .9, ease: "power2.in"}', round(end - 0.9, 3))
        return (look.title('close-n', 'Orchard', self.lay['name_y'], size=150, weight=750, track=-.045)
                + look.title('close-t', TAGLINE, self.lay['tag_y'], size=46, weight=500, track=-.01))

    def toast_css(self, sel='#toast'):
        """A screen-space toast, centred near the bottom of this format."""
        return f'      {sel}{{position:absolute;left:50%;top:{self.studio.canvas[1] - self.lay["toast_from_bottom"]}px;z-index:21}}\n'

    def write(self, slug, total, rig, tl, world, over, style, clips, kit, sound=None):
        """Write the story composition and index.html into the format's project; ``sound``: an ``sfx.Sound``."""
        studio = self.studio
        root = studio.out
        css = f'''
      #root{{position:absolute;inset:0;width:{studio.canvas[0]}px;height:{studio.canvas[1]}px;overflow:hidden;--acc:#8b8bf5}}
{rig.css()}{look.css(LOOK)}      #es-fade{{position:absolute;inset:0;background:#000;z-index:40;pointer-events:none}}
{style}'''
        init_js, tl_js = tl.script()
        body = rig.html(world, back=look.ground(LOOK), front=over + look.finish() + '<div id="es-fade"></div>')
        script = f'''{init_js}
      const tl = gsap.timeline({{ paused: true }});
      {tl_js}'''
        io.write(root, 'compositions/frames/01-story.html',
                 hf.composition_html('story', total, f'      <div class="clip" id="story-clip" data-start="0" data-duration="{total}">{body}</div>',
                                     style=css, script=script, links=[f'{kit}/css/orchard.css'], canvas=studio.canvas))
        io.write(root, 'index.html', hf.index_html(
            slug, total, [('scene-story', 'story', 'compositions/frames/01-story.html', 0, total)],
            clips, 'voice/final/clips', studio.theme, vo_bus=studio.mix['vo_bus'], bgm=None, canvas=studio.canvas,
            vo_chain=hf.gain_limiter(NARRATION_GAIN_DB),
            extra_audio=sound.write(root) if sound else ()))


def glow():
    return look.glow('es-glow', WIN, '235,235,245', spread=1.3, alpha=.16, z=-90)     # soft light behind the window, not a colour


def dim_layer(z=40):
    """The shade drawn over the board while a sheet or palette sits on top."""
    return (f'<div class="es-layer" id="es-dim" data-layout-allow-occlusion="" style="left:0;top:0;width:{ui.WIN_W}px;'
            f'height:{ui.WIN_H}px;border-radius:14px;background:rgba(12,12,20,.42);transform:translateZ({z}px)"></div>')


def board_back(tl, t, on=True):
    """Push the board behind an overlay (shade + soft blur) at ``t``, or bring it back."""
    if on:
        tl.to('#es-dim', '{autoAlpha: 1, duration: .3, ease: "power2.out"}', t)
        tl.fromto('#w', '{filter: "blur(0px)"}', '{filter: "blur(2.5px)", duration: .35, ease: "power2.out"}', t)
        tl.set('#w', '{attr: {"aria-hidden": "true"}}', t)                # a backdrop now: not meant to be read
    else:
        tl.to('#es-dim', '{autoAlpha: 0, duration: .3}', t)
        tl.to('#w', '{filter: "blur(0px)", duration: .3}', t)
        tl.set('#w', '{filter: "none", attr: {"aria-hidden": "false"}}', round(t + 0.31, 3))   # filters flatten 3D: drop it once clear
