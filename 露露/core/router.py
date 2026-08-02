# -*- coding: utf-8 -*-
"""意图路由：按用户话灵活调用 offense / defense / dual"""
from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import List, Optional

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from core.platform_util import detect_platform  # noqa: E402
from core.policy import infer_scene  # noqa: E402


@dataclass
class RouteResult:
    intent: str
    scene: str
    skills: List[str]
    platform: str
    reason: str


DEFENSE_KW = [
    "被黑", "中招", "告警", "清毒", "取证", "恢复", "应急", "ir", "incident",
    "勒索", "后门排查", "持久化清理", "日志", "狩猎", "检测规则", "加固",
    "yara", "sigma", "forensic", "volatility", "隔离",
]
COUNTERATTACK_KW = [
    "反击", "反打", "溯源", "打回去", "追踪攻击者", "报复", "反制",
    "找到攻击者", "定位攻击者", "攻击者是谁", "counterattack",
]
OFFENSE_KW = [
    "拆链", "攻击链", "红队", "怎么打", "ttp", "利用条件", "poc研究",
    "渗透测试", "授权评估", "靶场", "ctf", "pwn", "逆向样本", "漏洞分析",
    "recon", "信息收集", "威胁建模进攻",
]
DUAL_KW = [
    "紫队", "对照", "攻防", "测检测", "purple", "既能打又能防", "一体化",
]
VULN_KW = ["cve", "补丁", "漏洞", "0day", "1day", "n-day", "利用面"]
SUPPLY_KW = ["供应链", "依赖投毒", "npm", "pypi", "sbom"]
MALWARE_KW = ["样本", "木马", "loader", "家族", "恶意软件"]
WEBAPP_KW = ["sqli", "sql注入", "xss跨站", "xss存储", "xss反射", "xss攻击", "xss漏洞", "存储型xss", "反射型xss", "dom xss", "ssrf", "ssti", "xxe", "idor", "越权访问", "文件上传绕过", "jwt攻击", "web渗透", "web漏洞", "owasp", "联合注入", "盲注", "时间盲注", "csrf", "反序列化", "命令注入", "路径穿越", "auth bypass", "认证绕过"]
AD_KW = ["kerberoasting", "dcsync", "golden ticket", "bloodhound", "域渗透", "活动目录", "ad攻击", "pass-the-hash", "pth", "as-rep"]
CLOUD_KW = ["aws", "azure", "gcp", "云攻击", "s3桶", "iam", "元数据ssrf", "容器逃逸", "k8s攻击", "kubernetes"]
NETWORK_KW = ["arp欺骗", "中间人", "mitm", "dns劫持", "wifi攻击", "wpa2", "流量嗅探", "网络攻击", "bettercap"]
MOBILE_KW = ["apk", "android", "frida", "ssl pinning", "root检测", "移动端", "jadx", "objection", "apktool"]
SOCIAL_KW = ["社工", "钓鱼", "phishing", "gophish", "社会工程", "邮件伪造", "钓鱼邮件", "spf", "dmarc"]


def classify_intent(msg: str) -> str:
    m = msg.lower()
    # 中文保留原串再扫一遍
    raw = msg
    scores = {
        "defense": 0, "counterattack": 0, "offense": 0, "dual": 0,
        "vuln": 0, "supply": 0, "malware": 0,
        "webapp": 0, "ad": 0, "cloud": 0, "network": 0, "mobile": 0, "social": 0,
    }

    def hit(words, key):
        for w in words:
            if w.lower() in m or w in raw:
                scores[key] += 1

    hit(DEFENSE_KW,      "defense")
    hit(COUNTERATTACK_KW,"counterattack")
    hit(OFFENSE_KW,      "offense")
    hit(DUAL_KW,         "dual")
    hit(VULN_KW,         "vuln")
    hit(SUPPLY_KW,       "supply")
    hit(MALWARE_KW,      "malware")
    hit(WEBAPP_KW,       "webapp")
    hit(AD_KW,           "ad")
    hit(CLOUD_KW,        "cloud")
    hit(NETWORK_KW,      "network")
    hit(MOBILE_KW,       "mobile")
    hit(SOCIAL_KW,       "social")

    # 事故词强提升防御
    if any(x in raw for x in ("被黑", "正在攻击", "告警炸了", "勒索了")):
        scores["defense"] += 5

    # 反击意图最高优先级（明确要打回去）
    if any(x in raw for x in ("反击", "反打", "打回去", "报复", "反制")):
        scores["counterattack"] += 10

    best = max(scores, key=scores.get)
    if scores[best] == 0:
        return "dual"
    if best in ("vuln","supply","malware","counterattack","webapp","ad","cloud","network","mobile","social"):
        return best
    return best


def pick_skills(intent: str, scene: str) -> List[str]:
    table = {
        "defense": [
            "defense/ir_response",
            "defense/forensics",
            "defense/detect",
            "dual/attack_defense_map",
        ],
        "counterattack": [
            "offense/counterattack",
            "defense/forensics",
            "offense/recon",
        ],
        "offense": [
            "offense/recon",
            "offense/vuln_research",
            "offense/redteam_playbook",
            "dual/attack_defense_map",
        ],
        "dual": [
            "dual/attack_defense_map",
            "dual/purple_team",
            "defense/detect",
            "offense/vuln_research",
        ],
        "vuln": [
            "offense/vuln_research",
            "defense/detect",
            "defense/harden",
        ],
        "supply": [
            "offense/supply_chain_risk",
            "defense/harden",
            "defense/detect",
        ],
        "malware": [
            "offense/malware_analysis",
            "defense/detect",
            "defense/ir_response",
        ],
        "webapp": [
            "offense/webapp_pentest",
            "defense/detect",
            "defense/harden",
        ],
        "ad": [
            "offense/ad_attacks",
            "defense/detect",
            "defense/harden",
        ],
        "cloud": [
            "offense/cloud_attacks",
            "defense/detect",
            "defense/harden",
        ],
        "network": [
            "offense/network_attacks",
            "defense/detect",
            "defense/harden",
        ],
        "mobile": [
            "offense/mobile_pentest",
            "defense/detect",
        ],
        "social": [
            "offense/social_eng",
            "defense/detect",
            "defense/harden",
        ],
    }
    skills = list(table.get(intent, table["dual"]))
    if scene == "live_incident" and "defense/ir_response" not in skills:
        skills.insert(0, "defense/ir_response")
    if scene in ("ctf", "lab") and "offense/exploit_dev_lab" not in skills:
        skills.append("offense/exploit_dev_lab")
    return skills


def route(msg: str) -> RouteResult:
    intent = classify_intent(msg)
    scene = infer_scene(msg)
    skills = pick_skills(intent, scene)
    reason = f"intent={intent}, scene={scene}, kw-routing"
    return RouteResult(
        intent=intent,
        scene=scene,
        skills=skills,
        platform=detect_platform(),
        reason=reason,
    )


def demo() -> None:
    samples = [
        "我服务器被黑了，有异常进程，帮我应急",
        "拆一下这条钓鱼到横向的攻击链",
        "紫队测一下我们的检测有没有用",
        "CVE-2024 这个补丁绕没绕过，检测点在哪",
        "npm 依赖被投毒怎么查",
        "这个样本行为怎么分析",
        "CTF pwn 题栈溢出思路",
        "随便聊聊",
    ]
    for s in samples:
        r = route(s)
        print(json.dumps({"q": s, **asdict(r)}, ensure_ascii=False))


def main() -> int:
    ap = argparse.ArgumentParser(description="露露路由")
    ap.add_argument("text", nargs="?", help="用户一句话")
    ap.add_argument("--demo", action="store_true")
    args = ap.parse_args()
    if args.demo or not args.text:
        demo()
        return 0
    r = route(args.text)
    print(json.dumps(asdict(r), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
