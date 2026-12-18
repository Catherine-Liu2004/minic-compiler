"""Container commands. Source stays read-only; only /artifacts holds products."""
import argparse
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def execute(*arguments):
    return subprocess.run([str(x) for x in arguments], cwd=ROOT, check=False).returncode


def main():
    parser = argparse.ArgumentParser(description='mini-C Docker runner')
    parser.add_argument('command', choices=('demo', 'test', 'generate', 'compile', 'stage'))
    parser.add_argument('arguments', nargs=argparse.REMAINDER)
    args = parser.parse_args()
    if args.command == 'test':
        return execute(sys.executable, '-B', '-m', 'unittest', 'discover', '-s', 'tests', '-v', *args.arguments)
    if args.command == 'stage':
        return execute(sys.executable, '-B', 'scripts/stage_check.py', *args.arguments)
    parser.error(f'{args.command} 命令尚未接入')


if __name__ == '__main__':
    sys.exit(main())
