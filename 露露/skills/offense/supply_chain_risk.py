# -*- coding: utf-8 -*-
"""供应链投毒分析 — npm/pip/包名抢注/SBOM Skill"""
from __future__ import annotations

from skills._base import skill_result, platform_commands


def run(text: str, platform: str = "windows", scene: str = "unclear"):
    win_cmds = [
        "# ══════════════════════════════════════",
        "# SCA — 软件成分分析",
        "# ══════════════════════════════════════",
        "# pip 依赖审计",
        "pip install pip-audit",
        "pip-audit -r requirements.txt -o pip_audit.json --format json",
        "pip-audit --fix   # 自动升级有漏洞依赖",
        "",
        "# npm 依赖审计",
        "npm audit --json > npm_audit.json",
        "npm audit fix",
        "",
        "# Syft SBOM 生成",
        "# 安装: https://github.com/anchore/syft",
        "syft dir:. -o spdx-json > sbom.spdx.json",
        "syft image:<docker_image> -o cyclonedx-json > sbom_image.json",
        "",
        "# Grype 漏洞扫描 SBOM",
        "grype sbom:sbom.spdx.json -o json > grype_results.json",
        "grype dir:. --fail-on high",
        "",
        "# ══════════════════════════════════════",
        "# 包名抢注检测 (Typosquatting)",
        "# ══════════════════════════════════════",
        "pip install confused",
        "# confused 检测内部包是否存在同名公开包",
        "confused -l pip requirements.txt",
        "confused -l npm package.json",
        "",
        "# ══════════════════════════════════════",
        "# 可疑包行为分析",
        "# ══════════════════════════════════════",
        "# 1. 下载包但不安装",
        "pip download <suspicious_pkg> --no-deps -d ./pkg_download/",
        "# 2. 解压检查 setup.py / __init__.py / install_requires",
        "cd pkg_download && tar xf *.tar.gz && grep -r 'exec\\|eval\\|base64\\|socket' .",
        "# 3. 检查 install hooks",
        "cat setup.py | grep -E 'cmdclass|install_requires|scripts'",
        "",
        "# ══════════════════════════════════════",
        "# CI/CD 管道安全检查",
        "# ══════════════════════════════════════",
        "# 检查 GitHub Actions secrets 泄露",
        "grep -r 'github.token\\|secrets\\.' .github/workflows/",
        "# 检查固定版本 vs 浮动版本",
        "grep -E '^[^#].*[^=]=[^=]' requirements.txt  # 非固定版本",
        "# 锁定依赖",
        "pip freeze > requirements-lock.txt",
        "npm ci  # 使用 package-lock.json 精确安装",
    ]
    mac_cmds = [
        "# brew install syft grype",
        "# pip install pip-audit confused",
        "pip-audit -r requirements.txt -o pip_audit.json --format json",
        "npm audit --json > npm_audit.json",
        "syft dir:. -o spdx-json > sbom.spdx.json",
        "grype sbom:sbom.spdx.json -o json > grype_results.json",
        "confused -l pip requirements.txt",
        "pip download <suspicious_pkg> --no-deps -d ./pkg_download/",
    ]
    steps = platform_commands(platform, win_cmds, mac_cmds)

    return skill_result(
        name="offense/supply_chain_risk",
        summary="供应链风险分析：SCA审计、SBOM生成、包名抢注检测、CI/CD管道安全、可疑包行为分析",
        steps=steps,
        artifacts=[
            "pip_audit.json / npm_audit.json",
            "sbom.spdx.json（软件物料清单）",
            "grype_results.json（漏洞匹配结果）",
            "supply_chain_risk_report.md",
        ],
        detect_hooks=[
            "包安装时执行网络连接 → 沙箱监控 setup.py 安装钩子",
            "依赖中出现罕见包名 / 与内部包同名 → confused 告警",
            "CI/CD secrets 在日志中明文打印 → GitHub Secret Scanning",
            "SBOM diff：两次构建依赖哈希变化 → 供应链篡改指标",
        ],
        mitigate_hooks=[
            "所有依赖固定哈希版本（pip hash-checking mode）",
            "私有包仓库镜像 + 禁止直接访问 PyPI/npm（airgap 内网）",
            "CI/CD 集成 pip-audit/npm audit，高危漏洞 fail build",
            "定期生成 SBOM，存档对比历史版本",
            "GitHub Dependabot + Secret Scanning 自动告警",
            "代码审查包括 requirements.txt / package.json 变更",
        ],
        attck=["T1195","T1072","T1554","T1176"],
        knowledge_refs=["supply-chain-risk", "sbom-guide"],
    )
