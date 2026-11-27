"""Interface sound, synthesised here so it carries no licence: keys, clicks, pops, whooshes, chimes.

Each sound is a short deterministic waveform (no randomness without a fixed seed).
A film collects cues with ``Sound.at(t, name)`` from the same moments that drive the
picture, then ``Sound.write(out)`` renders the bank into ``assets/sfx/`` and returns the
``<audio>`` tags for ``hf.index_html(extra_audio=...)``. Overlapping cues go on
separate tracks.
"""
import os
import wave

import numpy as np

SR = 48000


def _env(n, attack, decay):
    t = np.arange(n) / SR
    a = np.clip(t / max(attack, 1e-4), 0, 1)
    return a * np.exp(-np.maximum(t - attack, 0) / decay)


def _noise(n, seed):
    return np.random.default_rng(seed).standard_normal(n)


def _lowpass(x, cutoff):
    a = np.exp(-2 * np.pi * cutoff / SR)
    y = np.empty_like(x); acc = 0.0
    for i, v in enumerate(x):
        acc = (1 - a) * v + a * acc
        y[i] = acc
    return y


def key(seed=1):
    """A soft mechanical key: a filtered tick and a low body."""
    n = int(0.09 * SR)
    t = np.arange(n) / SR
    tick = _lowpass(_noise(n, seed), 5200) * _env(n, 0.0005, 0.006)
    body = np.sin(2 * np.pi * 190 * t) * _env(n, 0.001, 0.025) * 0.5
    return tick * 1.6 + body


def click(seed=2):
    """A trackpad click: shorter and brighter than a key."""
    n = int(0.05 * SR)
    t = np.arange(n) / SR
    return _lowpass(_noise(n, seed), 7000) * _env(n, 0.0003, 0.004) * 1.4 + np.sin(2 * np.pi * 320 * t) * _env(n, 0.0005, 0.012) * 0.35


def pop(seed=3):
    """Something opening: a rising sine blip with a little air."""
    n = int(0.16 * SR)
    t = np.arange(n) / SR
    f = 380 + 520 * (1 - np.exp(-t / 0.03))
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(n, 0.003, 0.05)
    return tone * 0.7 + _lowpass(_noise(n, seed), 3000) * _env(n, 0.001, 0.02) * 0.25


def whoosh(d=0.6, seed=4):
    """Air moving: noise swept from low to high and back, swelling in the middle."""
    n = int(d * SR)
    x = _noise(n, seed)
    k = np.sin(np.linspace(0, np.pi, n))
    lo = _lowpass(x, 600); hi = _lowpass(x, 2600)
    return (lo * (1 - k) + hi * k) * k ** 1.6 * 0.9


def tick(seed=5):
    """A card settling: a muted wooden knock."""
    n = int(0.12 * SR)
    t = np.arange(n) / SR
    return np.sin(2 * np.pi * 140 * t) * _env(n, 0.001, 0.03) * 0.8 + _lowpass(_noise(n, seed), 1800) * _env(n, 0.0005, 0.008) * 0.6


def chime(seed=6):
    """A notification: two soft bell partials, a fifth apart."""
    n = int(0.9 * SR)
    t = np.arange(n) / SR
    out = np.zeros(n)
    for f, a, dly in ((880, .5, 0), (1318.5, .38, .07)):
        m = int(dly * SR)
        tt = t[:n - m]
        out[m:] += a * np.sin(2 * np.pi * f * tt) * np.exp(-tt / 0.35) * (1 + 0.3 * np.sin(2 * np.pi * f * 2.01 * tt))
    return out * _env(n, 0.002, 10)


def spark(seed=7):
    """Something ran for you: a quick bright arpeggio."""
    n = int(0.5 * SR)
    t = np.arange(n) / SR
    out = np.zeros(n)
    for i, f in enumerate((1046.5, 1318.5, 1568, 2093)):
        m = int(i * 0.045 * SR)
        tt = t[:n - m]
        out[m:] += 0.3 * np.sin(2 * np.pi * f * tt) * np.exp(-tt / 0.12)
    return out


BANK = {'key': key, 'click': click, 'pop': pop, 'whoosh': whoosh, 'tick': tick, 'chime': chime, 'spark': spark}


def write_wav(path, x, peak_db=-6.0):
    x = np.asarray(x, dtype=np.float64)
    x = x / (np.max(np.abs(x)) or 1) * 10 ** (peak_db / 20)
    fade = min(len(x), int(0.004 * SR))
    x[-fade:] *= np.linspace(1, 0, fade)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with wave.open(path, 'wb') as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR)
        f.writeframes((np.clip(x, -1, 1) * 32767).astype('<i2').tobytes())
    return len(x) / SR


class Sound:
    """Cues for one film. ``at(t, name, gain)``; ``gain`` is a volume 0–1 (default per sound)."""

    GAIN = {'key': .5, 'click': .5, 'pop': .4, 'whoosh': .45, 'tick': .5, 'chime': .38, 'spark': .35}

    def __init__(self):
        self.cues = []

    def at(self, t, name, gain=None):
        if name not in BANK:
            raise KeyError(f'unknown sound {name!r}; known: {sorted(BANK)}')
        self.cues.append((round(t, 3), name, self.GAIN[name] if gain is None else gain))

    def write(self, out, rel='assets/sfx', first_track=30):
        """Render the bank used into ``<out>/<rel>/`` and return the ``<audio>`` tags."""
        dur = {}
        for name in sorted({c[1] for c in self.cues}):
            dur[name] = round(write_wav(os.path.join(out, rel, f'{name}.wav'), BANK[name]()), 3)
        tags, busy = [], []                       # busy[i] = end time on track first_track + i
        for i, (t, name, g) in enumerate(sorted(self.cues)):
            lane = next((k for k, end in enumerate(busy) if end <= t), None)
            if lane is None:
                lane = len(busy); busy.append(0)
            busy[lane] = t + dur[name]
            tags.append(f'<audio id="sfx-{i}" src="{rel}/{name}.wav" data-start="{t}" data-duration="{dur[name]}" '
                        f'data-track-index="{first_track + lane}" data-volume="{g}"></audio>')
        return tags
