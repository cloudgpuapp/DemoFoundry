"""DemoFoundry engine: builds HyperFrames compositions for narrated product tutorials.

An episode generator (``episodes/<NN>-<slug>/gen.py``) imports the pieces it needs:

    from demofoundry import hf, cues, stage, fx, geom, scene, studio, theme, io

hf      HyperFrames output: timeline lines, sub-composition shell, index.html, audio attributes
cues    cue timeline: word times scoped by narration clip
stage   camera (named shots + moves) and the oversized cursor
fx      strokes, wipe reveal, typing, fly-in
geom    wires between nodes
studio  the demofoundry/ folder: config → theme, kit ui.py, kit assets sync
scene   scene-level helpers (state swaps, generate → result, explanation marks, media placeholders)
layout  world-coordinate layout relations (grid, panels, framing)
interact seek-safe typing, cursor paths and draw-on
theme   series look (colours, font, cursor, wording slots)
io      UTF-8 / LF file helpers
"""
__version__ = '0.1.0'


def _utf8_console():
    """Print ✓, ✗ and → on Windows too. Agents read our output through a pipe, which Python
    below 3.15 encodes with the ANSI code page (cp1252 and friends) unless told otherwise."""
    import sys
    for stream in (sys.stdout, sys.stderr):
        enc = (getattr(stream, 'encoding', None) or '').lower().replace('-', '')
        if enc != 'utf8' and hasattr(stream, 'reconfigure'):
            try:
                stream.reconfigure(encoding='utf-8', errors='replace')
            except (ValueError, OSError):
                pass


_utf8_console()
