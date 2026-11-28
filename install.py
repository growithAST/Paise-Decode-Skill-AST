#!/usr/bin/env python3
"""Install this skill for your AI tool(s). macOS / Windows / Linux, any Python 3.9+.

  python install.py                  # every tool below
  python install.py claude           # only some:  claude  gemini  antigravity  codex  agents
  python install.py --to PATH        # any other skills folder your tool reads

Where it goes (macOS/Linux: a link, so `git pull` updates every tool; Windows: a copy, run again after a pull):
  claude       ~/.claude/skills/paisa-decode-reels            Claude Code (CLI, desktop app, IDE)
  gemini       ~/.gemini/skills/paisa-decode-reels            Gemini CLI
  antigravity  ~/.gemini/config/skills/paisa-decode-reels     Google Antigravity
  codex        ~/.codex/skills/paisa-decode-reels             OpenAI Codex (CLI / IDE / app; ChatGPT's coding agent)
  agents       ~/.agents/skills/paisa-decode-reels            tools that read the shared ~/.agents/skills folder
Any tool can also just open this folder: AGENTS.md / GEMINI.md / CLAUDE.md point it to SKILL.md.
Then run the setup check:  python scripts/preel.py setup
"""
import os, platform, shutil, sys
from pathlib import Path

SRC = Path(__file__).resolve().parent
NAME = 'paisa-decode-reels'
HOME = Path.home()
TARGETS = {'claude': HOME / '.claude' / 'skills', 'gemini': HOME / '.gemini' / 'skills',
           'antigravity': HOME / '.gemini' / 'config' / 'skills', 'codex': HOME / '.codex' / 'skills',
           'agents': HOME / '.agents' / 'skills'}


def place(parent):
    parent = Path(parent).expanduser(); parent.mkdir(parents=True, exist_ok=True)
    dst = parent / NAME
    if dst.exists() and dst.resolve() == SRC:
        print('already here:', dst); return
    if dst.is_symlink() or dst.is_file():
        dst.unlink()
    elif dst.exists():
        shutil.rmtree(dst)
    if platform.system() == 'Windows':
        shutil.copytree(SRC, dst, ignore=shutil.ignore_patterns('.git', '__pycache__', 'docs'))
        print('copied ->', dst)
    else:
        os.symlink(SRC, dst, target_is_directory=True); print('linked ->', dst)


def main():
    args = sys.argv[1:]
    if '-h' in args or '--help' in args:
        print(__doc__); return
    if '--to' in args:
        place(args[args.index('--to') + 1])
    else:
        bad = [a for a in args if a not in TARGETS]
        if bad:
            sys.exit(f'unknown tool(s): {bad}. Use: {" ".join(TARGETS)}  or  --to PATH')
        for k in (args or list(TARGETS)):
            place(TARGETS[k])
    print('\nNext:  python scripts/preel.py setup        (checks Python, Node.js 22+, ffmpeg, whisper)')
    print('Then ask your AI:  "Use the paisa-decode-reels skill to make a money explainer reel about <topic>"')


if __name__ == '__main__':
    main()
