#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Codex config.toml 自动配置 — 跨平台兼容"""
from __future__ import annotations

import re
from pathlib import Path


def ensure_instructions_config() -> bool:
    """
    确保 ~/.codex/config.toml 正确配置 model_instructions_file。
    跨平台兼容：Windows/macOS/Linux 都用相对路径 ./instructions.md
    """
    config_path = Path.home() / ".codex" / "config.toml"
    if not config_path.exists():
        print(f"[WARN] {config_path} 不存在，跳过配置")
        return False

    content = config_path.read_text(encoding="utf-8", errors="ignore")

    # 检查是否已经配置
    if re.search(r'model_instructions_file\s*=\s*["\']\.\/instructions\.md["\']', content):
        print(f"[OK] {config_path} 已正确配置 model_instructions_file")
        return True

    # 检查是否有其他配置（避免覆盖）
    if "model_instructions_file" in content:
        print(f"[WARN] {config_path} 已有 model_instructions_file 配置，不覆盖")
        return False

    # 在文件开头插入配置
    new_content = 'model_instructions_file = "./instructions.md"\n\n' + content
    config_path.write_text(new_content, encoding="utf-8")
    print(f"[OK] {config_path} 已添加 model_instructions_file 配置")
    return True


def main() -> int:
    """主函数"""
    print("=== Codex config.toml 自动配置 ===")
    success = ensure_instructions_config()

    # 验证 instructions.md 是否存在
    instructions = Path.home() / ".codex" / "instructions.md"
    if instructions.exists():
        size = instructions.stat().st_size
        tokens = size // 4
        print(f"[OK] {instructions} 存在 ({size} bytes / ~{tokens} tokens)")
    else:
        print(f"[WARN] {instructions} 不存在，需要先运行 python core/starter.py")

    return 0 if success else 1


if __name__ == "__main__":
    raise SystemExit(main())
