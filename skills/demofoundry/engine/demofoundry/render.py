"""Render an episode with temp files and frame cache kept inside it.

  demofoundry render <episode> [--format NAME] [--output renders/x.mp4] [--frames-cache-dir DIR] [--temp-dir DIR] [--dry-run] [hyperframes render flags]

Unrecognised flags go to ``hyperframes render``. Frame rate defaults to the
studio's ``fps``. The HyperFrames version used is saved beside the video.
"""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys

from . import which
from .studio import Studio


def hf_command():
    return [*which.npx(), '--yes', 'hyperframes@latest']


def build_plan(ep, a, extra, fps):
    ep = Path(ep).resolve()
    resolve = lambda v, default: (ep / v).resolve() if v else ep / default
    output = resolve(a.output, f'renders/{ep.name}.mp4')
    if output.is_dir():
        sys.exit(f'✗ output is a folder: {output}')
    cache = resolve(a.frames_cache_dir, '_build/runtime-state/render-frames')
    temp = resolve(a.temp_dir, '_build/runtime-state/render-temp')
    rate = [] if any(x == '--fps' or x.startswith('--fps=') for x in extra) else ['--fps', str(fps)]
    args = ['render', str(ep), '--frames-cache-dir', str(cache), '--output', str(output), *rate, *extra]
    # macOS tools read TMPDIR, Windows reads TEMP and TMP.
    return {'episode': ep, 'output': output, 'cache': cache, 'temp': temp, 'args': args,
            'env': {'TEMP': str(temp), 'TMP': str(temp), 'TMPDIR': str(temp)}}


def main(argv=None):
    ap = argparse.ArgumentParser(prog='demofoundry render', description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('episode')
    ap.add_argument('--output', '-o')
    ap.add_argument('--format', help='a non-default format: renders <episode>/formats/<name>/')
    ap.add_argument('--frames-cache-dir')
    ap.add_argument('--temp-dir')
    ap.add_argument('--dry-run', action='store_true')
    a, extra = ap.parse_known_args(argv)
    fps = Studio(a.episode).config.get('fps', 60)
    if a.format:
        if not a.output:
            a.output = str(Path(a.episode).resolve() / 'renders' / f'{Path(a.episode).resolve().name}-{a.format}.mp4')
        a.episode = str(Path(a.episode) / 'formats' / a.format)
        if not (Path(a.episode) / 'index.html').is_file():
            sys.exit(f'✗ no {a.episode}/index.html: run demofoundry gen <episode> --format {a.format} first')
    plan = build_plan(a.episode, a, extra, fps)
    if a.dry_run:
        print(json.dumps({'args': plan['args'], 'env': plan['env']}, indent=2))
        return
    for d in (plan['temp'], plan['cache'], plan['output'].parent):
        d.mkdir(parents=True, exist_ok=True)
    env = {**os.environ, **plan['env']}
    code = subprocess.run([*hf_command(), *plan['args']], cwd=plan['episode'], env=env).returncode
    if code:
        sys.exit(code)
    version = subprocess.run([*hf_command(), '--version'], cwd=plan['episode'], capture_output=True, text=True).stdout.strip()
    plan['output'].with_suffix('.run.json').write_text(json.dumps({'hyperframes': version}, indent=2) + '\n', encoding='utf-8', newline='\n')
    print(f'✓ {plan["output"]} (HyperFrames {version})')


if __name__ == '__main__':
    main()
