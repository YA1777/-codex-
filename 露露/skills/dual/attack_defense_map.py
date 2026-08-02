# -*- coding: utf-8 -*-
"""攻防对照图谱 — ATT&CK TTP → 检测点 → 缓解措施三栏"""
from __future__ import annotations

from skills._base import skill_result


# TTP 三栏对照表：(TTP ID, 技术名, 攻击描述, 检测点, 缓解措施)
ATTACK_DEFENSE_MAP = [
    (
        "T1595", "主动扫描",
        "端口/服务扫描（nmap/masscan）、子域名枚举",
        "防火墙日志 SYN flood；DNS 查询量突增；WAF 扫描器 UA 识别",
        "IDS 检测扫描特征；速率限制；蜜罐混淆指纹；定期自扫资产",
    ),
    (
        "T1190", "利用面向公网应用",
        "Web 漏洞利用（SQLi/RCE/反序列化/文件上传）",
        "WAF 告警；异常 HTTP 状态码（500 批量）；应用错误日志异常",
        "WAF 部署；及时打补丁；输入验证；最小权限运行 Web 服务",
    ),
    (
        "T1059", "命令与脚本解释器",
        "PowerShell/cmd/bash 执行恶意命令、混淆 payload",
        "Event 4104 Script Block Logging；AMSI 告警；异常父进程（Office->PS）",
        "PowerShell CLM；AMSI 启用；白名单脚本签名；禁用 wscript/cscript",
    ),
    (
        "T1003", "OS 凭证转储",
        "Mimikatz LSASS 转储、SAM 文件读取、DCSync",
        "Event 4663 LSASS 访问；Sysmon 10 进程访问；AV 特征检测 mimikatz",
        "Credential Guard；LSA Protection(RunAsPPL)；特权账户 MFA；PAM 方案",
    ),
    (
        "T1021", "远程服务横向移动",
        "SMB/WMI/WinRM/RDP 横向，Pass-the-Hash/Pass-the-Ticket",
        "Event 4624 Type3 异常登录；SMB 访问非工作时间；CrackMapExec 特征流量",
        "SMB 签名；网络分段；禁用不必要服务；EDR 横向检测规则；BloodHound 路径分析",
    ),
    (
        "T1053", "计划任务/Job",
        "新建计划任务实现持久化或执行",
        "Event 4698 新建计划任务；Sysmon 1 schtasks.exe；非标准路径任务",
        "监控计划任务创建；白名单合法任务；限制 schtasks 创建权限",
    ),
    (
        "T1547", "注册表自启/引导持久化",
        "注册表 Run 键、服务、启动目录写入恶意路径",
        "Sysmon 13 注册表写入；新建服务 Event 7045；Autoruns 基线对比",
        "Autoruns 白名单基线；监控 Run 键变化；最小权限防止注册表写入",
    ),
    (
        "T1055", "进程注入",
        "DLL注入/CreateRemoteThread/Process Hollowing/Reflective DLL",
        "Sysmon 8 CreateRemoteThread；Malfind 内存可执行页；EDR 行为检测",
        "Credential Guard；Windows Defender ATP；内存保护 (ACG/CIG)；EDR 部署",
    ),
    (
        "T1041", "C2 数据外泄",
        "通过 HTTP/HTTPS/DNS 隧道将数据传出",
        "DNS 查询高熵域名；大流量异常外联；HTTPS 流量异常证书",
        "DNS RPZ；网络 DLP；SSL 解密检测；C2 框架流量特征 IDS 规则",
    ),
    (
        "T1195", "供应链投毒",
        "恶意 npm/pip 包、依赖混淆、构建系统投毒",
        "SCA 工具告警；包 hash 变化；构建日志异常网络连接",
        "依赖固定哈希；私有镜像仓库；CI/CD SCA 集成；SBOM 持续对比",
    ),
    (
        "T1486", "加密勒索",
        "大规模文件加密 + 勒索提示",
        "大量文件写操作（Event 4663）；卷影删除（vssadmin Event）；EDR 行为",
        "离线备份3-2-1；网络分段阻止传播；禁用 vssadmin；EDR 勒索行为检测",
    ),
    (
        "T1078", "有效账户滥用",
        "使用合法凭证登录（窃取/暴力/钓鱼获取）",
        "异常时间/地点登录；MFA 挑战频繁；凭证泄露情报命中",
        "MFA 全覆盖；有条件访问策略；密码管理器；凭证泄露监控",
    ),
]


def run(text: str, platform: str = "windows", scene: str = "unclear"):
    rows = []
    for tid, name, attack, detect, mitigate in ATTACK_DEFENSE_MAP:
        rows.append(f"### {tid} — {name}")
        rows.append(f"**攻击**: {attack}")
        rows.append(f"**检测**: {detect}")
        rows.append(f"**缓解**: {mitigate}")
        rows.append("")

    return skill_result(
        name="dual/attack_defense_map",
        summary="ATT&CK 攻防对照图谱：12条核心TTP，每条附攻击描述/检测点/缓解措施",
        steps=rows,
        artifacts=[
            "attack_defense_map.md（完整三栏对照表）",
        ],
        detect_hooks=[t[3] for t in ATTACK_DEFENSE_MAP],
        mitigate_hooks=[t[4] for t in ATTACK_DEFENSE_MAP],
        attck=[t[0] for t in ATTACK_DEFENSE_MAP],
        knowledge_refs=["attck-framework", "mitre-attck-navigator"],
    )
