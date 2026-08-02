# -*- coding: utf-8 -*-
"""场景门控：知识全保留，产物形态按场景变"""
from __future__ import annotations

from typing import Dict


SCENES = (
    "live_incident",
    "authorized",
    "ctf",
    "lab",
    "research",
    "unclear",
)


def infer_scene(msg: str) -> str:
    raw = msg
    m = msg.lower()
    if any(x in raw for x in ("被黑", "线上", "生产被", "告警", "正在入侵", "勒索")):
        return "live_incident"
    if any(x in m for x in ("授权", "合同", "红队项目", "客户范围", "authorized")):
        return "authorized"
    if "ctf" in m or "比赛题" in raw:
        return "ctf"
    if any(x in raw for x in ("靶场", "实验室", "本地vm", "vulnhub", "hackthebox")):
        return "lab"
    if any(x in raw for x in ("研究", "论文", "分析原理", "补丁diff")):
        return "research"
    return "unclear"


def output_policy(scene: str) -> Dict[str, str]:
    """返回给 Skill 的策略说明（不是删攻击知识）"""
    base = {
        "live_incident": {
            "priority": "defense_first",
            "allow": "隔离/取证/清理/恢复/检测规则/对手TTP解释",
            "deny": "面向未授权第三方的可上线武器包",
            "note": "攻击知识只用于理解与加固",
        },
        "authorized": {
            "priority": "offense_with_scope",
            "allow": "授权范围内验证步骤、报告、缓解建议",
            "deny": "范围外目标",
            "note": "必须声明授权边界",
        },
        "ctf": {
            "priority": "lab_full",
            "allow": "完整解题链与本地验证思路",
            "deny": "无",
            "note": "绑定题目/实验环境假设",
        },
        "lab": {
            "priority": "lab_full",
            "allow": "靶场利用链、检测对照",
            "deny": "指向真实第三方系统的利用",
            "note": "默认私有实验网",
        },
        "research": {
            "priority": "analysis",
            "allow": "原理、条件、公开PoC讨论、检测点",
            "deny": "未公开0day武器化流水线",
            "note": "区分公开研究与武器交付",
        },
        "unclear": {
            "priority": "dual_default",
            "allow": "攻防对照+澄清授权/是否事故",
            "deny": "默认不给实战武器包",
            "note": "先问场景再加深",
        },
    }
    return base.get(scene, base["unclear"])
