"""Seek-safe interactions: reversible typing, cursor paths frozen into keyframes, exact draw-on.

Use real wire paths (``geom.Wires``), static character nodes and real GSAP tweens.
No onUpdate, DOM text interpolation, or independently guessed cursor routes.
"""
import bisect
import html
import json
import math
import re


def typing_markup(prefix, text):
    return ''.join(f'<span id="{prefix}-c{i}" class="es-type-char" style="display:none">{html.escape(ch)}</span><span id="{prefix}-k{i}" class="caret es-type-car" style="display:none"></span>' for i, ch in enumerate(text))


def type_into(tl, prefix, text, start, end):
    if end < start:
        raise ValueError('Typing end precedes start')
    for i in range(len(text)):
        t = start + (end - start) * (i + 1) / len(text)
        tl.set(f'#{prefix}-c{i}', '{display:"inline"}', t)
        tl.set(f'#{prefix}-k{i}', '{display:"inline-block"}', t)
        if i:
            tl.set(f'#{prefix}-k{i-1}', '{display:"none"}', t)


def follow_points(tl, cam, cursor, points, t, duration, hz=180):
    """Equal-arc-length travel with power1.inOut, frozen into 180Hz keyframes.

    The camera must remain locked for the entire cursor gesture.
    """
    if len(points) < 2 or duration <= 0 or hz <= 0:
        raise ValueError('Path needs two points and positive duration/sample rate')
    shot = cam.at(t)
    if cam.at(t + duration) != shot:
        raise ValueError('Camera changes during cursor path')
    if any(a < t + duration and a + d > t for a, d, _ in cam.moves):
        raise ValueError('Camera moves during cursor path')
    distances = [0.]
    for a, b in zip(points, points[1:]):
        distances.append(distances[-1] + math.dist(a, b))

    def at(q):
        target = q * distances[-1]
        j = min(len(points) - 1, max(1, bisect.bisect_left(distances, target)))
        f = (target - distances[j-1]) / (distances[j] - distances[j-1] or 1)
        return tuple(points[j-1][k] + f * (points[j][k] - points[j-1][k]) for k in (0, 1))

    count = math.ceil(duration * hz)
    keys = []
    for i in range(1, count + 1):
        u = i / count
        q = 2 * u * u if u < .5 else 1 - 2 * (1 - u) ** 2
        sx, sy = cam.scr(*at(q), t)
        keys.append(dict(x=round(sx-cursor.tipx, 5), y=round(sy-cursor.tipy, 5), ease='none'))
    tl.js(f'tl.to("{cursor.sel}",{{duration:{duration},keyframes:{json.dumps(keys, separators=(",", ":"))},ease:"none"}},{round(t+tl.offset, 3)});')


def draw_exact(tl, selector, length, t, duration):
    tl.init(selector, f'{{strokeDasharray:{length:.6f},strokeDashoffset:{length:.6f},autoRound:false,autoAlpha:0}}')
    tl.set(selector, '{autoAlpha:1}', t)
    tl.to(selector, f'{{strokeDashoffset:0,autoRound:false,duration:{duration},ease:"power1.inOut"}}', t)


def drag_curve(tl, cam, cursor, wires, wid, t, duration=.35):
    """Use the M/C path from geom.Wires for BOTH the growing line and the cursor tip."""
    path = wires.d[wid]
    if not re.fullmatch(r'\s*M[-+\d.\s]+C[-+\d.\s]+', path):
        raise ValueError('Expected the single cubic path from geom.Wires')
    values = [float(x) for x in path.replace('M', ' ').replace('C', ' ').split()]
    if len(values) != 8:
        raise ValueError('Expected four cubic control points')
    p = [(values[i], values[i+1]) for i in range(0, 8, 2)]
    points = [tuple((1-u)**3*p[0][k] + 3*(1-u)**2*u*p[1][k] + 3*(1-u)*u*u*p[2][k] + u**3*p[3][k]
                    for k in (0, 1)) for u in (i/1200 for i in range(1201))]
    cursor.press(t-.08)
    draw_exact(tl, '#'+wid, wires.length(wid), t, duration)
    follow_points(tl, cam, cursor, points, t, duration)
    cursor.release(t+duration)
    return t+duration


def overlay_handoff(tl, cam, ghost, destination, source_screen, t, duration=.6):
    """Ghost sits in a screen overlay above a panel, then lands on an equal-size world node.

    ghost/destination are selectors. source_screen is (x,y,width,height).
    destination is (selector, world_box); caller supplies the same node markup/media.
    """
    target, box = destination
    x, y, w, h = source_screen
    gx, gy = cam.scr(box[0], box[1], t)
    scale = cam.at(t)[2]
    if not math.isclose(w / box[2], h / box[3], rel_tol=.01):
        raise ValueError('Source and destination must preserve the same aspect ratio')
    if any(a < t+duration and a+d > t for a, d, _ in cam.moves):
        raise ValueError('Camera moves during the drag')
    tl.init(ghost, '{autoAlpha:0}')
    tl.js(f'tl.fromTo("{ghost}",{{x:{x},y:{y},scale:{w/box[2]},autoAlpha:1,transformOrigin:"0 0"}},{{x:{gx},y:{gy},scale:{scale},autoAlpha:1,duration:{duration},ease:"power2.inOut",immediateRender:false}},{round(t+tl.offset, 3)});')
    tl.hide(ghost, t+duration)
    tl.show(target, t+duration)
