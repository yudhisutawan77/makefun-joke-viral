"""Viral AI One-Line Jokes — make.fun entry.

Writes exactly one original one-line joke about AI (<=280 chars)
to the output location resolved by _pick_output_target().
"""

import os
import sys
from pathlib import Path

JOKE_TEXT = (
    "My AI assistant starts every answer with 'as an AI language model' "
    "\u2014 it's the only coworker whose entire personality is a "
    "terms-of-service disclaimer."
)


def _pick_output_target():
    """Resolve where the entry text goes.

    Priority: ENTRY_OUT (file or directory) -> MAKEFUN_OUTPUT_DIR
    -> /output/entry.txt -> ./entry.txt (last resort).
    """
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        target = Path(entry_out)
        if target.suffix == ".txt" or target.is_file():
            return target
        return target / "entry.txt"
    makefun_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if makefun_dir:
        return Path(makefun_dir) / "entry.txt"
    return Path("/output/entry.txt")


def _check_single_line(text):
    """The bounty wants exactly one line of at most 280 characters."""
    lines = text.splitlines()
    assert len(lines) == 1, "entry must be a single line"
    assert len(lines[0]) <= 280, "entry exceeds 280 characters"
    return lines[0]


def _write_entry_atomic(target):
    checked = _check_single_line(JOKE_TEXT)
    target.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = target.with_suffix(".tmp")
    tmp_path.write_text(checked + "\n", encoding="utf-8")
    tmp_path.replace(target)
    return target


def main():
    try:
        target = _pick_output_target()
    except Exception:
        target = Path.cwd() / "entry.txt"
    try:
        written = _write_entry_atomic(target)
    except OSError:
        written = _write_entry_atomic(Path.cwd() / "entry.txt")
    sys.stdout.write("wrote %s (%d chars)\n" % (written, len(JOKE_TEXT)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
