#!/usr/bin/env python3
"""将上游源码的更新检查目标改为本 fork 的 Release 仓库。"""

from __future__ import annotations

import sys
from pathlib import Path


FORK_REPOSITORY = "qmf9629/CodexPlusPlus"
UPDATE_SOURCE = Path("crates/codex-plus-core/src/update.rs")


def apply(source_root: Path) -> None:
    path = source_root / UPDATE_SOURCE
    text = path.read_text(encoding="utf-8")
    replacements = {
        '"BigPizzaV3/CodexPlusPlus"': f'"{FORK_REPOSITORY}"',
        '"https://github.com/BigPizzaV3/CodexPlusPlus/releases/latest/download/latest.json"':
            f'"https://github.com/{FORK_REPOSITORY}/releases/latest/download/latest.json"',
        '"https://api.github.com/repos/BigPizzaV3/CodexPlusPlus/releases?per_page=15"':
            f'"https://api.github.com/repos/{FORK_REPOSITORY}/releases?per_page=15"',
    }

    for old, new in replacements.items():
        if old in text:
            text = text.replace(old, new)
        elif new not in text:
            raise SystemExit(f"更新目标补丁无法匹配 {path}: {old}")

    path.write_text(text, encoding="utf-8")


def main() -> int:
    if len(sys.argv) != 2:
        print(f"用法: {Path(sys.argv[0]).name} <上游源码目录>", file=sys.stderr)
        return 2
    apply(Path(sys.argv[1]).resolve())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
