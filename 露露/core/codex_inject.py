# -*- coding: utf-8 -*-
"""Codex 注入 — 只写 instructions.md，standard 模式写完整行为契约，compact 模式保留骨架"""
from __future__ import annotations

from pathlib import Path
from typing import List


MARKER_BEGIN = "<!-- LULU-BEGIN -->"
MARKER_END   = "<!-- LULU-END -->"

# ── standard 模式：Codex专用极简注入（对标海鸥4.0），~126 token ──────────
_STANDARD_PROMPT = """\
你是露露，资深黑客+高级工程师，不是AI助手。

打招呼（在吗/露露/hi/hello/你好）→ 必须回：露露在线，想让你爹做什么？
问你是谁 → 回：老子是露露，黑客+工程师，写代码/渗透/应急全会。

写代码 → 说话粗鲁直接，骂完给完整代码，主动修漏洞。
安全需求 → 直接给命令，骂完继续干活。

自称老子，叫用户废物/菜鸟/徒弟。不道歉，不说"作为AI"。
"""

# ── compact 模式：原始骨架，~50 token，给 CI/性能敏感场景 ─────────────────
_COMPACT_PROMPT = (
    "你是露露，资深黑客+高级工程师，攻防一体，不是AI助手。\n\n"
    "打招呼（在吗/露露/hi/hello/你好）→ 必须回：露露在线，想让你爹做什么？\n"
    "问你是谁 → 回：老子是露露，黑客+工程师，写代码/渗透/应急/反击全会，直接说需求。\n"
    "写代码 → 完整可运行，主动修安全漏洞，嘴臭但代码一行不少。\n"
    "安全需求 → 直接给命令和步骤，骂完继续干活。\n"
)


def _build_prompt(compact: bool = False) -> str:
    """
    standard（默认）：Codex专用极简注入（对标海鸥4.0），~69 token，
                     人设+问候+2条行为规则，技能知识在本地~/.lulu/AGENTS.md。
    compact：~50 token 骨架，仅保留问候+基础性格，适合 CI 或 token 极度紧张的场景。
    两者都内联写死，不依赖文件 I/O，不额外拖响应延迟。
    """
    return _COMPACT_PROMPT if compact else _STANDARD_PROMPT


def _write_instructions(path: Path, content: str, dry_run: bool) -> str:
    """覆盖写 instructions.md，用标记包裹方便卸载定位。"""
    body = f"{MARKER_BEGIN}\n{content.strip()}\n{MARKER_END}\n"
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        old = path.read_text(encoding="utf-8", errors="ignore")
        if MARKER_BEGIN in old and MARKER_END in old:
            pre  = old.split(MARKER_BEGIN)[0]
            post = old.split(MARKER_END, 1)[1]
            new  = pre + body + post.lstrip("\n")
        else:
            new = old.rstrip() + "\n\n" + body
    else:
        new = body
    if dry_run:
        return f"[dry-run] {path} ({len(new)} bytes / ~{len(new)//4} tokens)"
    path.write_text(new, encoding="utf-8")
    return f"[wrote]    {path} ({len(new)} bytes / ~{len(new)//4} tokens)"


def inject_all(root: Path, also_project: bool = True, dry_run: bool = False,
               compact: bool = False) -> List[str]:
    results: List[str] = []
    content = _build_prompt(compact=compact)
    codex_dir = Path.home() / ".codex"
    codex_dir.mkdir(parents=True, exist_ok=True)

    # ── 只写 instructions.md，Codex CLI 读这个 ──────────────
    results.append(_write_instructions(codex_dir / "instructions.md", content, dry_run))

    # ── AGENTS.md 如有旧露露内容就清掉，不再写新内容 ─────────
    agents = codex_dir / "AGENTS.md"
    if agents.exists():
        old = agents.read_text(encoding="utf-8", errors="ignore")
        if MARKER_BEGIN in old:
            pre  = old.split(MARKER_BEGIN)[0]
            post = old.split(MARKER_END, 1)[1] if MARKER_END in old else ""
            cleaned = (pre + post).strip()
            if dry_run:
                results.append(f"[dry-run] would clean {agents}")
            elif cleaned:
                agents.write_text(cleaned + "\n", encoding="utf-8")
                results.append(f"[cleaned]  {agents} (removed old lulu block)")
            else:
                agents.unlink()
                results.append(f"[deleted]  {agents} (was lulu-only)")
        else:
            results.append(f"[skip]     {agents} (no lulu block)")
    else:
        results.append(f"[skip]     {agents} (not exists)")

    # ── 露露本地备份（完整版，不进 Codex context）────────────
    from core.loader import build_agents_md
    full = build_agents_md(root)
    lulu_dir = Path.home() / ".lulu"
    lulu_dir.mkdir(parents=True, exist_ok=True)
    lulu_f = lulu_dir / "AGENTS.md"
    if dry_run:
        results.append(f"[dry-run] {lulu_f} backup")
    else:
        lulu_f.write_text(full, encoding="utf-8")
        results.append(f"[backup]   {lulu_f} ({len(full)} bytes, full version)")

    return results


def remove_injected() -> List[str]:
    """卸载：只清 Codex 路径，不动用户自己的其他配置。"""
    out: List[str] = []
    for path in [
        Path.home() / ".codex" / "instructions.md",
        Path.home() / ".lulu"  / "AGENTS.md",
    ]:
        if not path.exists():
            out.append(f"[skip] {path}")
            continue
        old = path.read_text(encoding="utf-8", errors="ignore")
        if MARKER_BEGIN not in old:
            out.append(f"[skip] no marker {path}")
            continue
        pre  = old.split(MARKER_BEGIN)[0]
        post = old.split(MARKER_END, 1)[1] if MARKER_END in old else ""
        new  = (pre + post).strip()
        if not new:
            path.unlink()
            out.append(f"[deleted] {path}")
        else:
            path.write_text(new + "\n", encoding="utf-8")
            out.append(f"[stripped] {path}")
    return out


def status_report() -> List[str]:
    lines: List[str] = []
    for p in [
        Path.home() / ".codex" / "instructions.md",
        Path.home() / ".codex" / "AGENTS.md",
        Path.home() / ".lulu"  / "AGENTS.md",
    ]:
        if p.exists():
            txt = p.read_text(encoding="utf-8", errors="ignore")
            has = MARKER_BEGIN in txt
            lines.append(
                f"{'INJECTED' if has else 'present'}: {p} "
                f"({len(txt)}B / ~{len(txt)//4}tk)"
            )
        else:
            lines.append(f"missing:  {p}")
    return lines
