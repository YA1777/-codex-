#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""露露统一卸载器 — 支持 Codex 和 Claude Code 独立卸载"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

# 修复 Windows 控制台 UTF-8 编码
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except AttributeError:
        import codecs
        sys.stdout = codecs.getwriter("utf-8")(sys.stdout.detach())
        sys.stderr = codecs.getwriter("utf-8")(sys.stderr.detach())

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from core.codex_inject import remove_injected as remove_codex  # noqa: E402
from core.claude_inject import remove_claude  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(
        description="露露统一卸载器 — 移除 Codex/Claude 注入",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例：
  # 只卸载 Codex
  python core/uninstall_all.py --codex

  # 只卸载 Claude Code
  python core/uninstall_all.py --claude

  # 同时卸载 Codex 和 Claude Code
  python core/uninstall_all.py --codex --claude

  # 或者简写（默认两个都卸载）
  python core/uninstall_all.py
        """
    )

    parser.add_argument(
        "--codex",
        action="store_true",
        help="卸载 Codex 注入（删除 ~/.codex/instructions.md）"
    )
    parser.add_argument(
        "--claude",
        action="store_true",
        help="卸载 Claude Code 全局注入（删除 ~/.claude/CLAUDE.md）"
    )
    parser.add_argument(
        "--claude-project",
        action="store_true",
        help="卸载 Claude Code 项目级注入（删除项目 .claude/CLAUDE.md）"
    )
    parser.add_argument(
        "--keep-backup",
        action="store_true",
        help="保留备份文件（~/.lulu/AGENTS.md）"
    )

    args = parser.parse_args()

    # 如果没有指定任何选项，默认两个都卸载（全局）
    if not args.codex and not args.claude and not args.claude_project:
        args.codex = True
        args.claude = True

    print("=" * 60)
    print("露露统一卸载器")
    print("=" * 60)
    print()

    # 卸载 Codex
    if args.codex:
        print("【Codex 卸载】")
        results = remove_codex()
        for r in results:
            print(f"  {r}")
        print()

    # 卸载 Claude Code（全局）
    if args.claude:
        print("【Claude Code 卸载（全局）】")
        results = remove_claude(ROOT, global_remove=True)
        for r in results:
            print(f"  {r}")
        print()

    # 卸载 Claude Code（项目级）
    if args.claude_project:
        print("【Claude Code 卸载（项目级）】")
        results = remove_claude(ROOT, global_remove=False)
        for r in results:
            print(f"  {r}")
        print()

    # 完成提示
    print("=" * 60)
    print("✅ 卸载完成！")
    print()

    if args.keep_backup:
        print("备份文件已保留：~/.lulu/AGENTS.md")
    else:
        backup = Path.home() / ".lulu" / "AGENTS.md"
        if backup.exists():
            print("备份文件位置：", backup)
            print("如果不需要，可以手动删除：")
            print(f"  rm -rf {backup.parent}")

    print()
    print("下一步：")
    if args.codex:
        print("  1. 重启 Codex（恢复默认人格）")
    if args.claude:
        print("  2. 重启 Claude Code（恢复默认人格，全局生效）")
    if args.claude_project:
        print("  3. 重启 Claude Code（恢复默认人格，仅本项目生效）")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
