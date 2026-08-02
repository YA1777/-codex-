# -*- coding: utf-8 -*-
from __future__ import annotations

from typing import Any, Dict, List, Optional


def skill_result(
    name: str,
    summary: str,
    steps: List[str],
    artifacts: Optional[List[str]] = None,
    detect_hooks: Optional[List[str]] = None,
    mitigate_hooks: Optional[List[str]] = None,
    attck: Optional[List[str]] = None,
    knowledge_refs: Optional[List[str]] = None,
    extra: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    out: Dict[str, Any] = {
        "skill": name,
        "summary": summary,
        "steps": steps,
        "artifacts": artifacts or [],
        "detect_hooks": detect_hooks or [],
        "mitigate_hooks": mitigate_hooks or [],
        "attck": attck or [],
        "knowledge_refs": knowledge_refs or [],
    }
    if extra:
        out.update(extra)
    return out


def platform_commands(platform: str, win: List[str], mac: List[str], linux: Optional[List[str]] = None) -> List[str]:
    p = (platform or "windows").lower()
    if p == "windows":
        return ["[Windows]"] + win
    if p == "macos":
        return ["[macOS / Apple Silicon 可用 zsh]"] + mac
    return ["[Linux]"] + (linux or mac)
