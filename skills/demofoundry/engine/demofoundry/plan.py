"""Read an episode's SCRIPT.md: placeholders left in it, and its cues.

The script stays Markdown for people. The engine reads two things from it: any
``<placeholder>`` still unfilled, and the cues (narration word → picture event)
that ``demofoundry audit`` checks against the generated timeline.
"""
from pathlib import Path
import re

PLACEHOLDER = re.compile(r'<[^<>\n]{2,80}>')
SECTION = re.compile(r'^##\s+(.*)$', re.M)


def section(text, title):
    """Body of the ``## title`` section (case-insensitive prefix match), '' if absent."""
    heads = list(SECTION.finditer(text))
    for i, h in enumerate(heads):
        if h.group(1).strip().lower().startswith(title.lower()):
            end = heads[i + 1].start() if i + 1 < len(heads) else len(text)
            return text[h.end():end]
    return ''


def script(ep):
    p = Path(ep) / 'SCRIPT.md'
    return p.read_text(encoding='utf-8') if p.is_file() else ''


def gaps(ep):
    """Placeholders like ``<one-line message>`` still in SCRIPT.md (a missing file counts as one)."""
    text = script(ep)
    if not text:
        return ['SCRIPT.md missing']
    return sorted(set(m.group(0) for m in PLACEHOLDER.finditer(text)))


def cues(ep):
    """Cues: [(clip, word, event)] from lines like ``- `sec2` `Generate` → click Generate``."""
    out = []
    for m in re.finditer(r'^[-*]\s+`([\w-]+)`\s+`([^`]+)`\s*(?:→|->)\s*(.+)$', section(script(ep), 'Cues'), re.M):
        out.append((m.group(1), m.group(2), m.group(3).strip()))
    return out
