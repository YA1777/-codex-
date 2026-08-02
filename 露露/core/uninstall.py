#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""露露一键删除：剥离全局注入 + 可选清理项目 AGENTS 标记"""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from core.codex_inject import remove_injected, MARKER_BEGIN, MARKER_END  # noqa: E402


def strip_project(root: Path) -> None:
    for name in ("AGENTS.md",):
        p = root / name
        if not p.exists():
            print(f"[skip] {p}")
            continue
        old = p.read_text(encoding="utf-8", errors="ignore")
        if MARKER_BEGIN not in old:
            # 若整文件是露露生成的可删
            if "露露" in old and len(old) < 50000:
                p.unlink()
                print(f"[deleted] {p}")
            else:
                print(f"[skip] no marker {p}")
            continue
        pre = old.split(MARKER_BEGIN)[0]
        post = old.split(MARKER_END, 1)[1] if MARKER_END in old else ""
        new = (pre + post).strip()
        if not new:
            p.unlink()
            print(f"[deleted] {p}")
        else:
            p.write_text(new + "\n", encoding="utf-8")
            print(f"[stripped] {p}")


def main() -> int:
    ap = argparse.ArgumentParser(description="露露卸载")
    ap.add_argument("--purge-state", action="store_true", help="删除 ~/.lulu 状态目录")
    ap.add_argument("--no-project", action="store_true", help="不动项目内 AGENTS.md")
    args = ap.parse_args()

    print("=== 露露 卸载 ===")
    for line in remove_injected():
        print(line)
    if not args.no_project:
        strip_project(ROOT)

    state = Path.home() / ".lulu"
    if args.purge_state and state.exists():
        shutil.rmtree(state, ignore_errors=True)
        print(f"[deleted] {state}")
    elif state.exists():
        print(f"[keep] {state} (加 --purge-state 可删)")

    print("操，露露卸干净了。还想装再 python core/starter.py")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
