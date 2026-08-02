#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""真实探测本机工具是否可用（不装假）"""
from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from core.platform_util import detect_platform, is_apple_silicon, arch, brew_prefix, extra_paths  # noqa: E402


def _patch_path() -> None:
    """Mac 上把 Homebrew bin 追加到 PATH，让 shutil.which 能找到工具"""
    import os
    extras = extra_paths()
    if not extras:
        return
    cur = os.environ.get("PATH", "")
    parts = cur.split(os.pathsep)
    for p in reversed(extras):
        if p not in parts:
            parts.insert(0, p)
    os.environ["PATH"] = os.pathsep.join(parts)


_patch_path()


# (显示名, 可执行名列表, 版本参数)
TOOLS = [
    ("python",    ["python", "python3"],          ["--version"]),
    ("git",       ["git"],                         ["--version"]),
    ("pip",       ["pip", "pip3"],                 ["--version"]),
    ("nmap",      ["nmap"],                        ["--version"]),
    ("yara",      ["yara", "yara64"],              ["--version"]),
    ("tshark",    ["tshark"],                      ["--version"]),
    ("wireshark", ["wireshark"],                   ["--version"]),
    ("vol",       ["vol", "vol.py", "volatility3"],["--help"]),
    ("nuclei",    ["nuclei"],                      ["-version"]),
    ("subfinder", ["subfinder"],                   ["-version"]),
    ("rg",        ["rg"],                          ["--version"]),
    ("curl",      ["curl"],                        ["--version"]),
]


def which_run(exes, args) -> tuple[bool, str]:
    for exe in exes:
        path = shutil.which(exe)
        if not path:
            continue
        try:
            p = subprocess.run(
                [path, *args],
                capture_output=True,
                text=True,
                timeout=8,
                encoding="utf-8",
                errors="ignore",
            )
            out = (p.stdout or p.stderr or "").strip().splitlines()
            first = out[0] if out else f"exit={p.returncode}"
            return True, f"{path} | {first[:120]}"
        except Exception as e:
            return False, f"{path} 调用失败: {e}"
    return False, "未在 PATH 中"


def check_lulu_modules() -> list[tuple[str, bool, str]]:
    results = []
    tests = [
        ("core.router", "from core.router import route; route('被黑了')"),
        ("core.policy", "from core.policy import infer_scene; infer_scene('ctf')"),
        ("core.loader", "from core.loader import list_skills; list_skills()"),
        ("skills.meta.skill_router", "from skills.meta.skill_router import run; run('测试')"),
    ]
    for name, code in tests:
        try:
            exec(code, {})
            results.append((name, True, "import+call ok"))
        except Exception as e:
            results.append((name, False, str(e)))
    return results


def main() -> int:
    print("=== 露露 工具真实探测 ===")
    print(f"platform={detect_platform()} arch={arch()} apple_silicon={is_apple_silicon()}")
    print(f"python={sys.version.split()[0]} executable={sys.executable}")
    print()

    ok_n = 0
    fail_n = 0
    for name, exes, args in TOOLS:
        good, detail = which_run(exes, args)
        mark = "OK" if good else "MISS"
        if good:
            ok_n += 1
        else:
            fail_n += 1
        print(f"[{mark:4}] {name:12} {detail}")

    print()
    print("--- 露露模块自测 ---")
    mod_fail = 0
    for name, good, detail in check_lulu_modules():
        mark = "OK" if good else "FAIL"
        if not good:
            mod_fail += 1
        print(f"[{mark:4}] {name:28} {detail}")

    print()
    print(f"PATH工具: ok={ok_n} miss={fail_n} | 模块失败={mod_fail}")
    print("说明: MISS 只表示本机没装该工具，不代表露露坏了。")
    # 模块失败才算硬失败
    return 1 if mod_fail else 0


if __name__ == "__main__":
    raise SystemExit(main())
