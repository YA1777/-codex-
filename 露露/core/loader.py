# -*- coding: utf-8 -*-
from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, List

ROOT = Path(__file__).resolve().parent.parent


def _read(path: Path) -> str:
    if not path.exists():
        return ""
    return path.read_text(encoding="utf-8", errors="ignore")


def load_persona(root: Path = ROOT) -> str:
    return _read(root / "prompts" / "persona.md")


def load_system(root: Path = ROOT) -> str:
    return _read(root / "prompts" / "system.md")


def load_prompt(name: str, root: Path = ROOT) -> str:
    return _read(root / "prompts" / name)


def list_skills(root: Path = ROOT) -> List[str]:
    skills_dir = root / "skills"
    names: List[str] = []
    if not skills_dir.exists():
        return names
    for domain in ("offense", "defense", "dual", "meta"):
        d = skills_dir / domain
        if not d.is_dir():
            continue
        for f in sorted(d.glob("*.py")):
            if f.name.startswith("_"):
                continue
            names.append(f"{domain}/{f.stem}")
    return names


def knowledge_stats(root: Path = ROOT) -> Dict:
    idx = root / "knowledge" / "index.json"
    cards = 0
    index_keys = 0
    if idx.exists():
        try:
            data = json.loads(idx.read_text(encoding="utf-8"))
            index_keys = len(data.get("entries", data.get("index", [])))
            cards = data.get("card_count", index_keys)
        except Exception:
            pass
    # 数 md/yaml 卡片
    kn = root / "knowledge"
    file_cards = 0
    if kn.exists():
        for p in kn.rglob("*"):
            if p.suffix.lower() in {".md", ".yml", ".yaml", ".json"} and p.name != "index.json":
                file_cards += 1
    return {"cards": max(cards, file_cards), "index_keys": index_keys, "files": file_cards}


def build_agents_md(root: Path = ROOT) -> str:
    """
    只写人设 + 系统工作流 + skill名称列表。
    不写 offense/defense prompt 内容，避免工具名触发杀毒软件。
    实际技能命令留在 skills/*.py，按需调用。
    """
    persona = load_persona(root)
    system = load_system(root)
    skills = list_skills(root)
    skill_lines = "\n".join(f"- {s}" for s in skills) or "- (none)"
    return f"""# 露露 (LULU) — 攻防一体增强包

## 身份
{persona.strip()}

## 系统工作流
{system.strip()}

## 已注册 Skills ({len(skills)}个)
{skill_lines}

## 硬规则
1. 先判断意图：defense / offense / dual / vuln / supply / malware / webapp / ad / cloud / network / mobile / social / counterattack
2. 编码场景：完整可运行代码，主动修安全漏洞，嘴臭但代码质量不打折
3. 安全场景：骂完继续干活，给完整步骤
4. 进攻类输出必须附 detect_hooks + mitigate_hooks
5. 线上事故：防御优先
6. Windows 与 macOS（含 Apple Silicon M1-M5）命令分平台给出
"""
