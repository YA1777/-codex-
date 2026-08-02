# -*- coding: utf-8 -*-
"""漏洞研究 / CVE分析 / PoC条件 Skill"""
from __future__ import annotations

from skills._base import skill_result, platform_commands


def run(text: str, platform: str = "windows", scene: str = "unclear"):
    win_cmds = [
        "# === CVE 快查 ===",
        "# searchsploit (Exploit-DB 本地镜像)",
        "searchsploit <keyword/CVE-ID>",
        "searchsploit -x <path/to/exploit>  # 查看源码",
        "searchsploit -m <path/to/exploit>  # 复制到当前目录",
        "",
        "# === Nuclei 模板扫描 ===",
        "# 安装: https://github.com/projectdiscovery/nuclei",
        "nuclei -u https://<TARGET> -t cves/ -severity critical,high",
        "nuclei -u https://<TARGET> -t exposures/ -t misconfigurations/",
        "nuclei -l targets.txt -t cves/ -o nuclei_results.txt",
        "",
        "# === NVD API 查漏洞详情 ===",
        "curl 'https://services.nvd.nist.gov/rest/json/cves/2.0?cveId=CVE-2021-44228'",
        "",
        "# === Metasploit 模块搜索 (研究用) ===",
        "msfconsole -q -x 'search type:exploit <keyword>; exit'",
        "",
        "# === PoC 可利用条件分析框架 ===",
        "# 1. 确认受影响版本范围",
        "# 2. 确认触发前置条件（认证/网络可达/特定配置）",
        "# 3. 找补丁 diff (GitHub compare view / patch-diff)",
        "# 4. 复现环境隔离（仅限授权/CTF/本地）",
        "",
        "# === 补丁 diff 分析 ===",
        "git clone <vendor_repo> && git log --oneline -20",
        "git diff <before_tag> <after_tag> -- <affected_file>",
        "",
        "# === CVSS 评分解读 ===",
        "# AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H = CVSS 10.0",
        "# AV=Attack Vector, AC=Complexity, PR=Privileges Required",
    ]
    mac_cmds = [
        "# brew install nuclei exploitdb",
        "searchsploit <keyword/CVE-ID>",
        "nuclei -u https://<TARGET> -t cves/ -severity critical,high",
        "nuclei -l targets.txt -t cves/ -o nuclei_results.txt",
        "curl 'https://services.nvd.nist.gov/rest/json/cves/2.0?cveId=CVE-2021-44228'",
        "git diff <before_tag> <after_tag> -- <affected_file>",
    ]
    steps = platform_commands(platform, win_cmds, mac_cmds)

    return skill_result(
        name="offense/vuln_research",
        summary="CVE分析、PoC条件梳理、补丁diff、Nuclei模板扫描",
        steps=steps,
        artifacts=[
            "nuclei_results.txt",
            "cve_analysis.md（漏洞原理+利用条件+修复建议）",
            "patch_diff.txt",
        ],
        detect_hooks=[
            "Nuclei 扫描 → WAF/IDS 特征：User-Agent 含 nuclei、大量 HTTP 探测请求",
            "Metasploit 扫描 → 特征性 HTTP header / payload 可被 IDS 识别",
            "搜索公开 exploit → 被动行为，无痕迹（Shodan/NVD查询）",
        ],
        mitigate_hooks=[
            "优先修复 CVSS ≥ 9.0 且 AV:N/PR:N 的漏洞，72小时内打补丁",
            "部署 Nuclei 对自身资产定期扫描（主动防御）",
            "WAF 规则覆盖已知 CVE payload 特征",
            "版本锁定与 SCA (Software Composition Analysis) 集成 CI/CD",
            "订阅 NVD/CERT 告警，建立漏洞响应 SLA",
        ],
        attck=["T1190", "T1203", "T1068", "T1212"],
        knowledge_refs=["cve/log4shell", "vuln-research-methodology"],
    )
