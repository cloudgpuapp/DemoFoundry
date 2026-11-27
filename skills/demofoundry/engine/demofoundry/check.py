"""Run ``hyperframes check`` on an episode.

  demofoundry check <episode> [hyperframes check flags]
"""
import subprocess
import sys

from .render import hf_command


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if not argv or argv[0] in ('-h', '--help'):
        sys.exit(__doc__)
    sys.exit(subprocess.run([*hf_command(), 'check', *argv]).returncode)


if __name__ == '__main__':
    main()
