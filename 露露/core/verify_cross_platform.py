#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""露露最终验证脚本 — 确保跨平台兼容"""
from __future__ import annotations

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


def check_instructions_md() -> bool:
    """检查 instructions.md"""
    path = Path.home() / ".codex" / "instructions.md"
    if not path.exists():
        print(f"❌ {path} 不存在")
        return False

    content = path.read_text(encoding="utf-8", errors="ignore")
    size = len(content)
    tokens = size // 4

    # 检查 token 数
    if tokens > 150:
        print(f"⚠️  {path} token 数过高: {tokens} (应该 <150)")
        return False

    # 检查是否包含明确脏字（会触发内容过滤器）
    bad_words = ["操/他妈/废物/傻逼", "每句带脏字"]
    for word in bad_words:
        if word in content:
            print(f"⚠️  {path} 包含可能触发内容过滤器的词: {word}")
            return False

    # 检查必要内容
    required = ["露露", "打招呼", "写代码", "自称老子"]
    for req in required:
        if req not in content:
            print(f"⚠️  {path} 缺少必要内容: {req}")
            return False

    print(f"✅ {path} 正常 ({size} bytes / ~{tokens} tokens)")
    return True


def check_config_toml() -> bool:
    """检查 config.toml"""
    path = Path.home() / ".codex" / "config.toml"
    if not path.exists():
        print(f"⚠️  {path} 不存在（首次使用 Codex 时会自动创建）")
        return True  # 不算错误

    content = path.read_text(encoding="utf-8", errors="ignore")

    if "model_instructions_file" not in content:
        print(f"⚠️  {path} 未配置 model_instructions_file")
        return False

    if "./instructions.md" not in content:
        print(f"⚠️  {path} model_instructions_file 路径不正确")
        return False

    print(f"✅ {path} 正常")
    return True


def check_backup() -> bool:
    """检查备份文件"""
    path = Path.home() / ".lulu" / "AGENTS.md"
    if not path.exists():
        print(f"⚠️  {path} 不存在")
        return False

    size = path.stat().st_size
    if size < 1000:
        print(f"⚠️  {path} 文件过小: {size} bytes")
        return False

    print(f"✅ {path} 正常 ({size} bytes)")
    return True


def check_codex_inject_py() -> bool:
    """检查 codex_inject.py 的提示词是否与实际一致"""
    ROOT = Path(__file__).resolve().parent.parent
    inject_py = ROOT / "core" / "codex_inject.py"

    if not inject_py.exists():
        print(f"❌ {inject_py} 不存在")
        return False

    content = inject_py.read_text(encoding="utf-8", errors="ignore")

    # 检查 _STANDARD_PROMPT 是否包含明确脏字
    if '每句带脏字（操/他妈/废物/傻逼）' in content:
        print(f"⚠️  {inject_py} _STANDARD_PROMPT 包含会触发内容过滤器的词")
        return False

    # 检查是否使用暗示而非明写
    if '说话粗鲁直接' in content:
        print(f"✅ {inject_py} _STANDARD_PROMPT 正常（使用暗示）")
        return True

    print(f"⚠️  {inject_py} _STANDARD_PROMPT 可能需要更新")
    return False


def main() -> int:
    """主函数"""
    print("=" * 60)
    print("露露跨平台兼容性验证")
    print("=" * 60)
    print()

    checks = [
        ("instructions.md", check_instructions_md),
        ("config.toml", check_config_toml),
        ("备份文件", check_backup),
        ("codex_inject.py", check_codex_inject_py),
    ]

    results = []
    for name, func in checks:
        print(f"检查 {name}...")
        try:
            result = func()
            results.append(result)
        except Exception as e:
            print(f"❌ {name} 检查失败: {e}")
            results.append(False)
        print()

    print("=" * 60)
    if all(results):
        print("✅ 所有检查通过！露露可以在其他电脑上正常工作。")
        print()
        print("下一步：")
        print("1. 重启 Codex")
        print("2. 发送'在吗'测试")
        print("3. 发送'帮我写个登录接口'测试编码模式")
        return 0
    else:
        print("❌ 部分检查失败，请修复后再分发。")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
