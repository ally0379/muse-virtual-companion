#!/usr/bin/env python3
"""Scaffold a virtual companion project from this skill's templates.

Usage:
    python3 scripts/init_companion.py [target_dir]

Defaults to ~/workspace/virtual-companion. Existing files are never
overwritten, so re-running is safe.
"""

import shutil
import sys
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = SKILL_ROOT / "templates"
PANELS = ["cards", "album", "wardrobe", "scenes", "stories", "backup"]


def copy_if_missing(src: Path, dst: Path) -> str:
    if dst.exists():
        return f"skip (exists)  {dst}"
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst)
    return f"created        {dst}"


def main() -> int:
    target = Path(sys.argv[1]).expanduser() if len(sys.argv) > 1 else (
        Path.home() / "workspace" / "virtual-companion"
    )
    if not TEMPLATES.is_dir():
        print(f"templates not found next to this script: {TEMPLATES}", file=sys.stderr)
        return 1

    for panel in PANELS:
        (target / panel).mkdir(parents=True, exist_ok=True)

    results = []
    for card in sorted((TEMPLATES / "cards").glob("*.md")):
        results.append(copy_if_missing(card, target / "cards" / card.name))
    for name in ["state.json", "proactive-log.md", "presets.md"]:
        results.append(copy_if_missing(TEMPLATES / name, target / name))

    print("\n".join(results))
    print(f"\nCompanion project ready at {target}")
    print("Next: pick a persona from presets.md, fill the eight cards,")
    print("then generate the face and body reference sheets into album/.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
