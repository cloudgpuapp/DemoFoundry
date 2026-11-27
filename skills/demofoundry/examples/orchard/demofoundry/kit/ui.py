"""Orchard: a made-up project tracker, the showcase product.

Components return markup; geometry functions return world boxes (x, y, w, h) in
1x px, so a generator can frame, point at and fly any part without measuring a
screenshot. Child ids are ``<instance id>-<part>``.

The window is built from separate parts (frame, sidebar, top bar, header, one
layer per column) so the film can lift them apart in depth and put them back.
"""
from dataclasses import dataclass, field

R3 = lambda v: round(v, 3)

# ───────────────────────── geometry (window-relative) ─────────────────────────
WIN_W, WIN_H = 1440, 900
SIDE_W, TOP_H, HEAD_H = 232, 52, 112
BOARD_X, BOARD_Y = SIDE_W + 28, TOP_H + HEAD_H          # first column's top-left
COL_W, COL_GAP, COLHEAD_H = 272, 16, 38
CARD_PAD, CARD_W, CARD_GAP = 8, 256, 8
SEARCH = (SIDE_W + 1208 - 18 - 32 - 10 - 96 - 10 - 240 - 10 - 80, 10, 240, 32)   # see top(): laid out right to left
AUTO_BTN = (SEARCH[0] - 10 - 132, 10, 132, 32)                                 # the Automations button, left of Search
PAL_W = 680
ROW_H, PAL_IN_H, PAL_GRP_H, PAL_FOOT_H = 46, 64, 36, 42
TEXT_MIN = 11.5          # smallest text in the window (card id, kbd caps)
TEXT_BODY = 14.5         # card titles: what the viewer must read on the board

PEOPLE = {'MK': '#d13438', 'JS': '#5b5bd6', 'AL': '#0b7d70', 'RT': '#b45f06', 'NV': '#b8327f'}
LABELS = {'Bug': ('#c62a2f', '#fdecec'), 'Feature': ('#4343b8', '#eeeefc'), 'Design': ('#b0307f', '#fbeaf4'),
          'Infra': ('#a35c00', '#fff3e0'), 'Docs': ('#0b7d70', '#e3f7f4')}


def card_h(lines):
    return 94 if lines == 1 else 113


@dataclass
class Card:
    cid: str
    title: str
    label: str
    who: str
    due: str
    pri: int = 2
    lines: int = 1


@dataclass
class Column:
    name: str
    ring: str
    cards: list = field(default_factory=list)


def col_x(i): return BOARD_X + i * (COL_W + COL_GAP)


def card_rect(cols, ci, k, win=(0, 0)):
    """World box of card ``k`` in column ``ci`` (the column as listed, before any move)."""
    y = BOARD_Y + COLHEAD_H + CARD_PAD
    for c in cols[ci].cards[:k]:
        y += card_h(c.lines) + CARD_GAP
    return (win[0] + col_x(ci) + CARD_PAD, win[1] + y, CARD_W, card_h(cols[ci].cards[k].lines))


def slot_rect(cols, ci, k, lines=1, win=(0, 0)):
    """Where a card of ``lines`` would sit at index ``k`` of column ``ci``."""
    y = BOARD_Y + COLHEAD_H + CARD_PAD
    for c in cols[ci].cards[:k]:
        y += card_h(c.lines) + CARD_GAP
    return (win[0] + col_x(ci) + CARD_PAD, win[1] + y, CARD_W, card_h(lines))


def col_rect(cols, ci, win=(0, 0), extra=0):
    h = COLHEAD_H + CARD_PAD * 2 + sum(card_h(c.lines) + CARD_GAP for c in cols[ci].cards) - CARD_GAP + extra
    return (win[0] + col_x(ci), win[1] + BOARD_Y, COL_W, h)


def board_rect(cols, win=(0, 0)):
    h = max(col_rect(cols, i)[3] for i in range(len(cols)))
    return (win[0] + BOARD_X, win[1] + BOARD_Y, len(cols) * COL_W + (len(cols) - 1) * COL_GAP, h)


def win_rect(win=(0, 0)): return (win[0], win[1], WIN_W, WIN_H)


# ───────────────────────── icons (simple strokes, 24 grid) ─────────────────────────
ICONS = {
    'inbox': '<path d="M3 13h5l2 3h4l2-3h5"/><path d="M5 5h14l2 8v6H3v-6z"/>',
    'me': '<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/>',
    'projects': '<rect x="3" y="4" width="7" height="16" rx="2"/><rect x="14" y="4" width="7" height="10" rx="2"/>',
    'cycles': '<path d="M20 12a8 8 0 1 1-3-6.2"/><path d="M20 4v5h-5"/>',
    'views': '<path d="M3 6h18M3 12h18M3 18h12"/>',
    'search': '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>',
    'move': '<path d="M5 12h14"/><path d="M13 6l6 6-6 6"/>',
    'assign': '<circle cx="9" cy="8" r="4"/><path d="M2 21c1-4 3.5-6 7-6 2 0 3.6.6 4.8 1.8"/><path d="M19 14v6M16 17h6"/>',
    'label': '<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="8.5" r="1.5"/>',
    'date': '<rect x="3" y="5" width="18" height="16" rx="3"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    'priority': '<path d="M5 20V10M12 20V4M19 20v-7"/>',
}


def icon(name):
    return f'<svg viewBox="0 0 24 24">{ICONS[name]}</svg>'


def avatar(who):
    return f'<span class="or-av" style="background:{PEOPLE[who]}">{who}</span>'


# ───────────────────────── components ─────────────────────────
def card(cid, c, x, y, hot=False, extra=''):
    fg, bg = LABELS[c.label]
    bars = ''.join(f'<i class="{"on" if i < c.pri else ""}" style="height:{4 + i * 4}px"></i>' for i in range(3))
    return (f'<div class="or-card or-ui{" is-hot" if hot else ""}" id="{cid}" style="left:{R3(x)}px;top:{R3(y)}px;height:{card_h(c.lines)}px"{extra}>'
            f'<div class="or-id">{c.cid}</div><div class="or-ct">{c.title}</div>'
            f'<div class="or-meta"><span class="or-lab" style="color:{fg};background:{bg}">{c.label}</span>'
            f'<span class="or-pri">{bars}</span><span class="or-due">{c.due}</span>{avatar(c.who)}</div></div>')


def column(wid, cols, i, skip=(), extra_h=0, count2=None):
    """One column as its own layer (``<wid>-col<i>``): header, background, cards (``<wid>-c<i>-<k>``)."""
    c = cols[i]
    x, y = col_x(i), BOARD_Y
    _, _, _, h = col_rect(cols, i, extra=extra_h)
    cards = ''
    for k, cd in enumerate(c.cards):
        if (i, k) in skip:
            continue
        r = card_rect(cols, i, k)
        cards += card(f'{wid}-c{i}-{k}', cd, r[0] - x, r[1] - y)
    return (f'<div class="or-part or-col" id="{wid}-col{i}" style="left:{x}px;top:{y}px">'
            f'<div class="or-colhead"><span class="or-ring" style="border-color:{c.ring}"></span>{c.name}'
            f'<span class="or-n" id="{wid}-n{i}">{len(c.cards)}</span>'
            + (f'<span class="or-n" id="{wid}-n{i}b" style="margin-left:-14px;opacity:0">{count2}</span>' if count2 is not None else '')
            + f'<span class="or-plus">+</span></div>'
            f'<div class="or-colbg" id="{wid}-colbg{i}" style="position:absolute;left:0;top:{COLHEAD_H - 8}px;height:{h - COLHEAD_H + 8}px"></div>'
            f'{cards}</div>')


def sidebar(wid, active='Projects'):
    nav = [('inbox', 'Inbox', '3'), ('me', 'My issues', ''), ('projects', 'Projects', ''), ('cycles', 'Cycles', ''), ('views', 'Views', '')]
    rows = ''.join(f'<div class="or-nav{" is-on" if n == active else ""}">{icon(k)}{n}'
                   f'{f"<span class=or-count>{c}</span>" if c else ""}</div>' for k, n, c in nav)
    teams = ''.join(f'<div class="or-nav"><span class="or-dot" style="background:{col}"></span>{n}</div>'
                    for n, col in (('Product', '#5b5bd6'), ('Design', '#d6409f'), ('Platform', '#12a594')))
    return (f'<div class="or-part or-side" id="{wid}-side"><div class="or-ws"><span class="or-logo"></span>Brightside</div>'
            f'{rows}<div class="or-sec">Teams</div>{teams}</div>')


def top(wid):
    return (f'<div class="or-part or-top" id="{wid}-top"><div class="or-crumb">Product <i>/</i> Projects <i>/</i> <b>Sprint 14</b></div>'
            f'<span class="or-sp"></span><button class="or-btn or-autobtn" id="{wid}-autobtn"><span class="or-bolt"></span>Automations</button>'
            f'<div class="or-search" id="{wid}-search">{icon("search").replace("<svg", "<svg width=16 height=16 style=stroke:#a1a1aa;fill:none;stroke-width:2")}'
            f'Search<span class="or-kbd">⌘K</span></div>'
            f'<div class="or-avs">{"".join(avatar(w) for w in ("MK", "JS", "AL"))}</div>'
            f'<button class="or-btn is-pri">Share</button></div>')


def head(wid, title='Sprint 14', dates='Nov 10 – Nov 24', progress=62):
    return (f'<div class="or-part or-head" id="{wid}-head"><div class="or-title"><h1>{title}</h1><span>{dates}</span>'
            f'<div class="or-prog"><div class="or-bar"><i style="width:{progress}%"></i></div>{progress}%</div></div>'
            f'<div class="or-tabs"><span class="or-tab is-on">Board</span><span class="or-tab">List</span><span class="or-tab">Timeline</span>'
            f'<span class="or-sp"></span><span class="or-chip">+ Filter</span></div></div>')


def window(wid, x, y, cols, skip=(), extra_h=None, counts2=None):
    """The whole app window at world (x, y). ``skip``: (column, card) pairs left out
    (a card the film animates on its own). ``extra_h``: {column: px} to grow a column."""
    extra_h, counts2 = extra_h or {}, counts2 or {}
    parts = (f'<div class="or-part or-frame" id="{wid}-frame"></div><div class="or-part or-sidebg" id="{wid}-sidebg"></div>'
             + sidebar(wid) + top(wid) + head(wid)
             + ''.join(column(wid, cols, i, skip, extra_h.get(i, 0), counts2.get(i)) for i in range(len(cols))))
    # the camera crops the window on purpose (close shots, narrow formats)
    return f'<div class="or-win or-ui" id="{wid}" data-layout-allow-overflow="" style="left:{R3(x)}px;top:{R3(y)}px">{parts}</div>'


PARTS = ('frame', 'sidebg', 'side', 'top', 'head')          # then col0..colN


def part_ids(wid, cols):
    return [f'{wid}-{p}' for p in PARTS] + [f'{wid}-col{i}' for i in range(len(cols))]


# ───────────────────────── command palette ─────────────────────────
def palette_h(n_rows):
    return PAL_IN_H + PAL_GRP_H + n_rows * ROW_H + 10 + PAL_FOOT_H + 1


def _rows(pid, rows, tag, hidden=False):
    vis = ';visibility:hidden;opacity:0' if hidden else ''
    return (f'<div id="{pid}-{tag}" style="position:absolute;left:8px;right:8px;top:0{vis}">'
            + ''.join(f'<div class="or-row" id="{pid}-{tag}{i}">{icon(ic)}<span>{lab}</span>'
                      f'{f"<span class=or-kbd>{k}</span>" if k else ""}</div>' for i, (ic, lab, k) in enumerate(rows))
            + '</div>')


def palette(pid, x, y, rows, typed_html='', placeholder='Type a command or search…', ctx=None, sel=0, alt=None):
    """Command palette. ``rows``: [(icon, label_html, kbd)], ids ``<pid>-r<i>`` in block ``<pid>-r``;
    ``alt``: a second, hidden set (``<pid>-a<i>`` in ``<pid>-a``) for the filtered results.
    The row area ``<pid>-rows`` has an explicit height (tween it when the set changes);
    the selection bar is ``<pid>-sel`` (move it with y). ``typed_html``: e.g. typing spans."""
    n = max(len(rows), len(alt or ()))
    rws = _rows(pid, rows, 'r') + (_rows(pid, alt, 'a', hidden=True) if alt else '')
    ctx_html = f'<span class="or-pal-ctx" id="{pid}-ctx">{ctx}</span>' if ctx else ''
    return (f'<div class="or-pal or-ui" id="{pid}" style="left:{R3(x)}px;top:{R3(y)}px">'
            f'<div class="or-pal-in">{icon("search")}{ctx_html}<span class="or-pal-ph" id="{pid}-ph">{placeholder}</span>'
            f'<span class="or-pal-tt" id="{pid}-tt">{typed_html}</span><span class="or-kbd or-pal-esc">esc</span></div>'
            f'<div class="or-pal-grp" id="{pid}-grp">Actions</div>'
            f'<div class="or-pal-rows" id="{pid}-rows" style="height:{len(rows) * ROW_H + 10}px"><div class="or-pal-sel" id="{pid}-sel" style="top:{sel * ROW_H}px"></div>{rws}</div>'
            f'<div class="or-pal-foot"><span><span class="or-kbd">↑</span><span class="or-kbd">↓</span> to navigate</span>'
            f'<span><span class="or-kbd">↵</span> to run</span></div></div>')


def palette_row_rect(x, y, i):
    return (x + 8, y + PAL_IN_H + PAL_GRP_H + i * ROW_H, PAL_W - 16, ROW_H)


def toast(tid, x, y, html):
    return f'<div class="or-toast or-ui" id="{tid}" style="left:{R3(x)}px;top:{R3(y)}px"><i></i><span>{html}</span></div>'


# ───────────────────────── automation rule (drawer) ─────────────────────────
AUTO_W = 600
AUTO_ROW_H = 64


def automation(aid, x, y, rows):
    """An automation rule being written. ``rows``: [(keyword, [(chip id, empty text, filled html), …])].
    Every chip is drawn twice in the same place: ``<aid>-<chip>-e`` (dashed, empty) and
    ``<aid>-<chip>-f`` (filled, hidden); swap them on the word that fills it."""
    body = ''
    for kw, chips in rows:
        cells = ''.join(f'<span class="or-slot"><span class="or-chip-e" id="{aid}-{c}-e">{e}</span>'
                        f'<span class="or-chip-f" id="{aid}-{c}-f">{f}</span></span>' for c, e, f in chips)
        body += f'<div class="or-rule"><span class="or-kw">{kw}</span>{cells}</div>'
    return (f'<div class="or-auto or-ui" id="{aid}" style="left:{R3(x)}px;top:{R3(y)}px;width:{AUTO_W}px">'
            f'<div class="or-auto-h"><span class="or-bolt"></span>New automation<span class="or-sp"></span>'
            f'<span class="or-toggle" id="{aid}-on"><i></i></span></div>{body}'
            f'<div class="or-auto-f"><span>Runs on every board in <b>Product</b></span><button class="or-btn is-pri" id="{aid}-save">Save rule</button></div></div>')


def automation_h(n_rows):
    return 64 + n_rows * AUTO_ROW_H + 16 + 60


def badge(bid, text):
    """Small 'automation ran' badge that sits on a card's top edge."""
    return f'<span class="or-ran or-ui" id="{bid}"><span class="or-bolt"></span>{text}</span>'
