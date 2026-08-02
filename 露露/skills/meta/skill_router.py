# -*- coding: utf-8 -*-
"""统一技能调度入口 — 按意图动态派发到具体 skill"""
from __future__ import annotations

import importlib
import sys
from pathlib import Path
from typing import Any, Dict, Optional

ROOT = Path(__file__).resolve().parent.parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from skills._base import skill_result  # noqa: E402


# intent -> [skill dotted paths] 优先级列表
ROUTE_TABLE: Dict[str, list] = {
    "defense":  ["defense.ir_response", "defense.forensics", "defense.detect", "defense.harden"],
    "offense":  ["offense.recon", "offense.vuln_research", "offense.redteam_playbook"],
    "dual":     ["dual.attack_defense_map", "dual.purple_team"],
    "vuln":     ["offense.vuln_research", "defense.detect", "defense.harden"],
    "supply":   ["offense.supply_chain_risk", "defense.harden", "defense.detect"],
    "malware":  ["offense.malware_analysis", "defense.detect", "defense.ir_response"],
    "ctf":      ["offense.exploit_dev_lab", "offense.vuln_research"],
    "lab":      ["offense.exploit_dev_lab", "offense.redteam_playbook"],
}


def _load(dotted: str):
    """加载 skills.<dotted> 模块，失败返回 None"""
    try:
        return importlib.import_module(f"skills.{dotted}")
    except ImportError:
        return None


def run(text: str, intent: str = "dual", platform: str = "windows",
        scene: str = "unclear", skill_override: Optional[str] = None) -> Dict[str, Any]:
    """
    主入口：按 intent 派发，返回合并后的 skill_result dict。
    skill_override: 强制指定单个 skill dotted（如 'defense.ir_response'）
    """
    if skill_override:
        skill_list = [skill_override]
    else:
        skill_list = ROUTE_TABLE.get(intent, ROUTE_TABLE["dual"])

    results = []
    errors = []
    for dotted in skill_list:
        mod = _load(dotted)
        if mod is None:
            errors.append(f"missing:{dotted}")
            continue
        try:
            out = mod.run(text, platform=platform, scene=scene)
            results.append(out)
        except Exception as e:
            errors.append(f"{dotted}:{e}")

    if not results:
        return skill_result(
            name="skill_router",
            summary=f"intent={intent} 无可用 skill，errors={errors}",
            steps=["检查 skills/ 目录是否齐全"],
        )

    # 合并：第一个作为主体，追加其余的 steps/artifacts
    merged = results[0]
    for extra in results[1:]:
        merged["steps"] += extra.get("steps", [])
        merged["artifacts"] += extra.get("artifacts", [])
        for k in ("detect_hooks", "mitigate_hooks", "attck", "knowledge_refs"):
            merged[k] = list(dict.fromkeys(merged.get(k, []) + extra.get(k, [])))

    merged["skill"] = f"skill_router[{intent}]"
    merged["_dispatched"] = skill_list
    merged["_errors"] = errors
    return merged
