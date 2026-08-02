#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""露露垃圾清理 — 清理 Codex 临时文件 + 项目缓存"""
from pathlib import Path
import shutil

def cleanup():
    results = []

    # 1. Codex 临时 state 文件（.tmp-开头的）
    codex_dir = Path.home() / '.codex'
    tmp_states = list(codex_dir.glob('.codex-global-state.json.tmp-*'))
    if tmp_states:
        for f in tmp_states:
            try:
                f.unlink()
                results.append(f'[删除] {f.name}')
            except Exception as e:
                results.append(f'[失败] {f.name}: {e}')
        results.append(f'[总计] 清理了 {len(tmp_states)} 个临时state文件')
    else:
        results.append('[OK] 无临时state文件')

    # 2. Codex tmp 目录下的锁文件
    tmp_dir = codex_dir / 'tmp'
    if tmp_dir.exists():
        locks = list(tmp_dir.rglob('*.lock')) + list(tmp_dir.rglob('.lock*'))
        if locks:
            for f in locks:
                try:
                    f.unlink()
                    results.append(f'[删除] tmp/{f.relative_to(tmp_dir)}')
                except Exception as e:
                    results.append(f'[失败] tmp/{f.relative_to(tmp_dir)}: {e}')
        else:
            results.append('[OK] tmp/ 无锁文件')

    # 3. 项目 __pycache__ 和 .pyc
    project = Path(__file__).parent
    pycache = list(project.rglob('__pycache__'))
    pyc = list(project.rglob('*.pyc'))
    if pycache or pyc:
        for d in pycache:
            try:
                shutil.rmtree(d)
                results.append(f'[删除] {d.relative_to(project)}')
            except Exception as e:
                results.append(f'[失败] {d.relative_to(project)}: {e}')
        for f in pyc:
            try:
                f.unlink()
                results.append(f'[删除] {f.relative_to(project)}')
            except Exception as e:
                results.append(f'[失败] {f.relative_to(project)}: {e}')
        results.append(f'[总计] 清理了 {len(pycache)} 个 __pycache__ + {len(pyc)} 个 .pyc')
    else:
        results.append('[OK] 项目无缓存文件')

    # 4. 检查是否还有 AGENTS.md（应该已经没了）
    agents = codex_dir / 'AGENTS.md'
    if agents.exists():
        results.append(f'[警告] {agents} 仍然存在！')
    else:
        results.append('[OK] AGENTS.md 已清理')

    return results

if __name__ == '__main__':
    print('=== 露露垃圾清理 ===\n')
    for line in cleanup():
        print(line)
    print('\n清理完成！')
