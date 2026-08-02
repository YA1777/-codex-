#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""露露统一启动器 — 支持 Codex 和 Claude Code 独立启动"""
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

from core.codex_inject import inject_all as inject_codex, status_report as status_codex  # noqa: E402
from core.claude_inject import inject_claude, status_claude  # noqa: E402
from core.config_codex import ensure_instructions_config  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(
        description="露露统一启动器 — 攻防一体 Codex/Claude 增强包",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例：
  # 只启动 Codex
  python core/start_all.py --codex

  # 只启动 Claude Code
  python core/start_all.py --claude

  # 同时启动 Codex 和 Claude Code
  python core/start_all.py --codex --claude

  # 或者简写（默认两个都启动）
  python core/start_all.py

  # 查看状态
  python core/start_all.py --status

  # 测试模式（不实际写入）
  python core/start_all.py --dry-run
        """
    )

    parser.add_argument(
        "--codex",
        action="store_true",
        help="启动 Codex 注入（写入 ~/.codex/instructions.md）"
    )
    parser.add_argument(
        "--claude",
        action="store_true",
        help="启动 Claude Code 注入（写入全局 ~/.claude/CLAUDE.md）"
    )
    parser.add_argument(
        "--claude-project",
        action="store_true",
        help="启动 Claude Code 项目级注入（写入项目级 .claude/CLAUDE.md）"
    )
    parser.add_argument(
        "--status",
        action="store_true",
        help="查看当前注入状态"
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="测试模式（不实际写入文件）"
    )
    parser.add_argument(
        "--compact",
        action="store_true",
        help="使用 compact 模式（仅对 Codex 有效，~50 tokens）"
    )

    args = parser.parse_args()

    # 如果没有指定任何选项，默认两个都启动（全局注入）
    if not args.codex and not args.claude and not args.claude_project and not args.status:
        args.codex = True
        args.claude = True

    print("=" * 60)
    print("露露统一启动器")
    print("=" * 60)
    print()

    # 查看状态
    if args.status:
        print("【Codex 状态（全局）】")
        for line in status_codex():
            print(f"  {line}")
        print()

        print("【Claude Code 状态（全局）】")
        for line in status_claude(ROOT, check_global=True):
            print(f"  {line}")
        print()

        print("【Claude Code 状态（项目级）】")
        for line in status_claude(ROOT, check_global=False):
            print(f"  {line}")
        print()
        return 0

    # 启动 Codex
    if args.codex:
        print("【Codex 注入】")
        targets = inject_codex(
            root=ROOT,
            also_project=False,  # 不写项目级配置
            dry_run=args.dry_run,
            compact=args.compact,
        )
        for t in targets:
            print(f"  {t}")

        # 自动配置 Codex config.toml
        if not args.dry_run:
            print()
            ensure_instructions_config()
        print()

    # 启动 Claude Code（全局）
    if args.claude:
        print("【Claude Code 注入（全局）】")
        targets = inject_claude(
            project_root=ROOT,
            global_inject=True,
            dry_run=args.dry_run,
        )
        for t in targets:
            print(f"  {t}")
        print()

    # 启动 Claude Code（项目级）
    if args.claude_project:
        print("【Claude Code 注入（项目级）】")
        targets = inject_claude(
            project_root=ROOT,
            global_inject=False,
            dry_run=args.dry_run,
        )
        for t in targets:
            print(f"  {t}")
        print()

    # 完成提示
    print("=" * 60)
    if args.dry_run:
        print("✅ 测试完成（未实际写入文件）")
    else:
        print("✅ 注入完成！")
        print()
        print("下一步：")
        if args.codex:
            print("  1. 重启 Codex")
            print("  2. 发送'在吗'测试 Codex")
        if args.claude:
            print("  3. 重启 Claude Code")
            print("  4. 在任意项目中发送'在吗'测试 Claude Code（全局生效）")
        if args.claude_project:
            print("  5. 重启 Claude Code")
            print("  6. 在本项目中发送'在吗'测试 Claude Code（仅本项目生效）")
        print()
        print("验证：")
        print("  python core/start_all.py --status")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
