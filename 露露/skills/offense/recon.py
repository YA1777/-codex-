# -*- coding: utf-8 -*-
"""侦察/信息收集 Skill — recon"""
from __future__ import annotations

from skills._base import skill_result, platform_commands


def run(text: str, platform: str = "windows", scene: str = "unclear"):
    win_cmds = [
        "# === 域名/IP 信息收集 ===",
        "nmap -sV -sC -p- --open -T4 <TARGET> -oA recon_nmap",
        "nmap --script vuln -p 80,443,8080,8443 <TARGET>",
        "",
        "# === 子域名枚举 ===",
        "# 安装: pip install subfinder  或  choco install subfinder",
        "subfinder -d <DOMAIN> -o subdomains.txt",
        "amass enum -passive -d <DOMAIN> -o amass_out.txt",
        "",
        "# === Web 指纹 ===",
        "curl -sI https://<TARGET> | Select-String 'Server|X-Powered-By|Set-Cookie'",
        "# whatweb: pip install whatweb  或用 docker",
        "whatweb -a 3 https://<TARGET>",
        "",
        "# === 端口快扫 (masscan) ===",
        "masscan -p1-65535 <TARGET_IP> --rate=1000 -oG masscan_out.txt",
        "",
        "# === Google Dork ===",
        'site:<DOMAIN> filetype:pdf OR filetype:xls OR filetype:env',
        'site:<DOMAIN> inurl:admin OR inurl:login OR inurl:config',
        "",
        "# === Shodan (需要 API key) ===",
        "pip install shodan",
        "shodan search 'hostname:<DOMAIN>' --fields ip_str,port,org",
        "",
        "# === theHarvester ===",
        "theHarvester -d <DOMAIN> -l 200 -b google,bing,linkedin",
        "",
        "# === 结果汇总 ===",
        "# 合并所有 IP/域名 -> targets.txt，作为后续扫描输入",
    ]
    mac_cmds = [
        "# === macOS / Apple Silicon ===",
        "# brew install nmap subfinder amass masscan",
        "nmap -sV -sC -p- --open -T4 <TARGET> -oA recon_nmap",
        "subfinder -d <DOMAIN> -o subdomains.txt",
        "amass enum -passive -d <DOMAIN> -o amass_out.txt",
        "whatweb -a 3 https://<TARGET>",
        "shodan search 'hostname:<DOMAIN>' --fields ip_str,port,org",
        "theHarvester -d <DOMAIN> -l 200 -b google,bing,linkedin",
    ]
    steps = platform_commands(platform, win_cmds, mac_cmds)

    return skill_result(
        name="offense/recon",
        summary="系统性侦察：端口/服务识别、子域名枚举、Web指纹、Shodan/OSINT",
        steps=steps,
        artifacts=[
            "recon_nmap.xml / .gnmap / .nmap",
            "subdomains.txt",
            "amass_out.txt",
            "masscan_out.txt",
            "targets.txt（汇总目标列表）",
        ],
        detect_hooks=[
            "大量端口扫描 → 防火墙日志 SYN flood / 半连接异常",
            "子域名暴力枚举 → DNS 查询量突增，短时间大量 NXDOMAIN",
            "User-Agent 特征：nmap、masscan、subfinder 默认 UA 可被 WAF 识别",
            "Shodan 爬取留痕 → 服务 banner 被采集（被动，无法阻止）",
        ],
        mitigate_hooks=[
            "部署 IDS/IPS 规则检测 nmap/masscan 扫描特征（SYN 速率限制）",
            "DNS RPZ 限制外部区域传输，监控 DNS 查询频率异常",
            "WAF 拦截已知扫描器 UA，返回蜜罐响应混淆指纹",
            "最小化对外服务暴露面，关闭不必要端口，使用非标准端口迷惑",
            "定期自测：主动用 subfinder/shodan 搜自己资产",
        ],
        attck=["T1595", "T1592", "T1590", "T1589"],
        knowledge_refs=["recon-methodology", "osint-tools"],
    )
