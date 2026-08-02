#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""露露 — 一键启动 / 全局 Codex·Claude 注入"""
from __future__ import annotations

import argparse
import json
import os
import platform
import shutil
import sys
from datetime import datetime, timezone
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
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from core.platform_util import detect_platform, is_apple_silicon  # noqa: E402
from core.codex_inject import inject_all, status_report  # noqa: E402
from core.loader import load_persona, load_system, list_skills, knowledge_stats  # noqa: E402
from core.config_codex import ensure_instructions_config  # noqa: E402


BANNER = r"""
 __
|  |   __ __  |  |  __ __
|  |  |  |  | |  | |  |  |   露露 LULU
|__|  |_____| |__| |_____|   攻防一体 Codex 增强包
"""


def _write_state(action: str) -> None:
    state_dir = Path.home() / ".lulu"
    state_dir.mkdir(parents=True, exist_ok=True)
    state = {
        "action": action,
        "time": datetime.now(timezone.utc).isoformat(),
        "platform": detect_platform(),
        "apple_silicon": is_apple_silicon(),
        "root": str(ROOT),
        "python": sys.version.split()[0],
    }
    (state_dir / "last_run.json").write_text(
        json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8"
    )


def cmd_start(args: argparse.Namespace) -> int:
    print(BANNER)
    print("=== 露露 启动 ===")
    print(f"平台: {detect_platform()} | Apple Silicon: {is_apple_silicon()}")
    print(f"根目录: {ROOT}")
    print()

    persona = load_persona()
    system = load_system()
    print(f"[OK] persona 长度 {len(persona)} 字")
    print(f"[OK] system  长度 {len(system)} 字")

    skills = list_skills()
    print(f"[OK] skills  共 {len(skills)} 个: {', '.join(skills) or '(空)'}")

    ks = knowledge_stats()
    print(f"[OK] knowledge 卡片约 {ks.get('cards', 0)} 条 / 索引键 {ks.get('index_keys', 0)}")

    targets = inject_all(
        root=ROOT,
        also_project=not args.no_project,
        dry_run=args.dry_run,
        compact=args.compact,
    )
    print()
    print("注入目标:")
    for t in targets:
        print(f"  - {t}")

    # 自动配置 Codex config.toml
    print()
    if not args.dry_run:
        ensure_instructions_config()

    _write_state("start")
    print()
    print("操，露露上线了。废物徒弟用 codex / claude 开项目就会吃到人格与路由。")
    print("验证: python core/check_tools.py")
    print("卸载: python core/uninstall.py")
    print("路由试跑: python core/router.py --demo")
    return 0


def cmd_status(_: argparse.Namespace) -> int:
    print("=== 露露 状态 ===")
    print(f"平台: {detect_platform()} | M系列: {is_apple_silicon()}")
    for line in status_report():
        print(line)
    skills = list_skills()
    print(f"skills: {len(skills)} -> {skills}")
    print(f"knowledge: {knowledge_stats()}")
    state = Path.home() / ".lulu" / "last_run.json"
    if state.exists():
        print(f"last_run: {state.read_text(encoding='utf-8')}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="露露启动器")
    parser.add_argument("--dry-run", action="store_true", help="只打印不写文件")
    parser.add_argument("--no-project", action="store_true", help="不写项目级 AGENTS.md")
    parser.add_argument("--compact", action="store_true", help="精简 prompt（~50 token），适合 CI / token 敏感场景，默认 standard ~380 token")
    sub = parser.add_subparsers(dest="cmd")
    sub.add_parser("start", help="注入并启动")
    sub.add_parser("status", help="查看状态")
    args = parser.parse_args()
    if args.cmd == "status":
        return cmd_status(args)
    # 默认 start
    return cmd_start(args)


if __name__ == "__main__":
    raise SystemExit(main())
