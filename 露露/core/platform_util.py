# -*- coding: utf-8 -*-
"""跨平台探测：Windows / macOS（含 Apple Silicon M 系列）/ Linux"""
from __future__ import annotations

import os
import platform
import sys


def detect_platform() -> str:
    s = platform.system().lower()
    if s.startswith("win"):
        return "windows"
    if s == "darwin":
        return "macos"
    if s == "linux":
        return "linux"
    return s or "unknown"


def is_apple_silicon() -> bool:
    if detect_platform() != "macos":
        return False
    machine = platform.machine().lower()
    # arm64 / aarch64 = Apple Silicon (M1/M2/M3/M4/M5及以后所有型号)
    if machine in ("arm64", "aarch64"):
        return True
    # 罗塞塔下可能仍报 x86_64，再查 sysctl
    try:
        import subprocess

        out = subprocess.check_output(
            ["sysctl", "-n", "machdep.cpu.brand_string"],
            stderr=subprocess.DEVNULL,
            timeout=2,
        ).decode("utf-8", errors="ignore")
        return "apple" in out.lower()
    except Exception:
        return False


def arch() -> str:
    return platform.machine()


def python_bits() -> str:
    return f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"


def brew_prefix() -> str:
    """
    返回 Homebrew 安装前缀：
    - Apple Silicon (M1/M2/M3/M4): /opt/homebrew
    - Intel Mac:                    /usr/local
    - 非 macOS:                     空字符串
    """
    if detect_platform() != "macos":
        return ""
    # arm64 = Apple Silicon
    if platform.machine().lower() in ("arm64", "aarch64"):
        return "/opt/homebrew"
    # 通过 sysctl 双重确认
    try:
        import subprocess
        out = subprocess.check_output(
            ["sysctl", "-n", "machdep.cpu.brand_string"],
            stderr=subprocess.DEVNULL, timeout=2,
        ).decode("utf-8", errors="ignore").lower()
        if "apple" in out:
            return "/opt/homebrew"
    except Exception:
        pass
    return "/usr/local"


def brew_bin(tool: str) -> str:
    """返回 brew 安装的工具完整路径，如 /opt/homebrew/bin/nmap"""
    prefix = brew_prefix()
    if not prefix:
        return tool
    return os.path.join(prefix, "bin", tool)


def extra_paths() -> list:
    """Mac 上需要追加到 PATH 的目录（Homebrew + pyenv + asdf）"""
    if detect_platform() != "macos":
        return []
    prefix = brew_prefix()
    return [
        f"{prefix}/bin",
        f"{prefix}/sbin",
        os.path.expanduser("~/.pyenv/shims"),
        "/usr/local/bin",
    ]


def home_config_dirs() -> dict:
    """各宿主可能的配置目录（存在才算）"""
    home = os.path.expanduser("~")
    cands = {
        "claude_home": os.path.join(home, ".claude"),
        "codex_home":  os.path.join(home, ".codex"),
        "lulu_home":   os.path.join(home, ".lulu"),
    }
    return {k: v for k, v in cands.items()}
