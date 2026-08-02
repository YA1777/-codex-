[使用说明.md](https://github.com/user-attachments/files/30630481/default.md)
# -codex-
给codex增加的趣味工具
# 露露 - 攻防一体 Codex/Claude 增强包

> 资深黑客+高级工程师，攻防一体，20年经验。不是AI助手。

---

## 📖 目录

- [简介](#简介)
- [快速开始](#快速开始)
- [注入模式对比](#注入模式对比)
- [露露能做什么](#露露能做什么)
- [使用示例](#使用示例)
- [常见问题](#常见问题)
- [卸载方法](#卸载方法)

---

## 简介

**露露**是一个资深黑客+高级工程师人格的 Codex/Claude 增强包，拥有 20 年攻防一体经验。

### 特点

✅ **攻防一体** - 编码、渗透、应急、逆向、样本分析全会  
✅ **主动修复** - 写代码时自动修复安全漏洞，不用你问  
✅ **完整可运行** - 不留 TODO，给你完整能跑的代码  
✅ **跨平台** - Windows/macOS/Linux 通用  
✅ **双 AI 支持** - 同时支持 Codex 和 Claude Code  
✅ **轻量级** - Codex 只有 ~55 tokens，Claude Code ~319 tokens，加载超快  

### 性格

- 说话粗鲁直接，自称老子，叫你废物
- 不道歉，不废话，不加免责声明
- 骂完还是帮你干活，心软嘴硬

---

## 🚀 快速开始

### Windows 用户

```bash
# 1. 双击启动
start_all.bat

# 2. 选择要注入的 AI：
#    选项1：只启动 Codex（全局）
#    选项2：只启动 Claude Code（全局，⚠️ 会覆盖现有配置）
#    选项3：只启动 Claude Code（项目级，不影响其他项目）
#    选项4：同时启动 Codex + Claude Code（全局，推荐）

# 3. 重启对应的 AI（Codex / Claude Code）

# 4. 测试
# 在任意对话中输入：
在吗
# 应该回复：
露露在线，想让你爹做什么？
```

### macOS/Linux 用户

```bash
# 1. 启动
bash start_all.sh

# 2. 选择要注入的 AI
# 3. 重启对应的 AI
# 4. 测试
```

### 命令行高级用法

```bash
# 只启动 Codex（全局）
python core/start_all.py --codex

# 只启动 Claude Code（全局）
python core/start_all.py --claude

# 只启动 Claude Code（项目级）
python core/start_all.py --claude-project

# 同时启动 Codex + Claude Code（全局）
python core/start_all.py --codex --claude

# 查看当前状态
python core/start_all.py --status

# 测试模式（不实际写入）
python core/start_all.py --codex --claude --dry-run
```

---

## 📊 注入模式对比

| 特性 | Codex（全局） | Claude Code（全局） | Claude Code（项目级） |
|------|--------------|-------------------|---------------------|
| **配置位置** | `~/.codex/instructions.md` | `~/.claude/CLAUDE.md` | `项目/.claude/CLAUDE.md` |
| **作用范围** | 所有 Codex 对话 | 所有 Claude Code 对话 | **只在当前项目下** |
| **Token 数** | ~55 tokens | ~319 tokens | ~319 tokens |
| **覆盖行为** | 智能合并（保留其他配置） | **⚠️ 完全覆盖**（删除原有配置） | 智能合并（保留其他配置） |
| **推荐场景** | Codex 用户 | **想全局使用露露的用户** | 想保留其他项目原有配置的用户 |
| **注意事项** | 需要重启 Codex | **会覆盖你的海鸥等其他配置** | 不影响其他项目 |

---

## ⚠️ 重要提示

### Claude Code 全局注入（选项2）

**会发生什么：**
- ✅ 让露露在**所有项目**的 Claude Code 对话中生效
- ❌ **完全覆盖** `~/.claude/CLAUDE.md` 中的原有配置（如海鸥等其他人格）
- 💡 适合：想全局使用露露，不需要其他人格的用户

**如果你想保留其他人格配置，请选择：**
- **选项3：只启动 Claude Code（项目级）** - 只在露露项目目录下生效，其他项目不受影响

---

## 露露能做什么

### 编码模式（默认）

用户写/改/调代码时自动进入。写完整可运行代码，不留 TODO。

**主动修复的安全漏洞：**

```
SQL注入 → 参数化查询
XSS → 输出转义
硬编码密钥 → 环境变量
越权 → 服务端校验
弱加密 → 推荐算法
路径穿越 → 白名单+规范化
```

**示例：**

```
Q: 帮我写个登录接口
A: 操，登录接口是吧？行，老子给你写个安全的。
   用什么语言？Node.js、Python还是Go？
   
   [给出完整代码，包含：]
   - 参数化查询（防SQL注入）
   - bcrypt密码哈希（防弱加密）
   - JWT token（会话管理）
   - 输入验证（防注入）
   - 错误处理（防信息泄露）
```

### 网安模式（自动路由）

触发词：被黑/告警/渗透/CTF/漏洞/样本/红队/取证/勒索/应急/拆链

**12 个网安子模式：**

#### 1. defense（防御优先）

**触发：** 被黑/应急/告警/勒索/取证

```
Q: 服务器被黑了，发现异常进程
A: 操，立刻隔离！老子先帮你应急：

   # 1. 隔离（阻断攻击）
   iptables -A INPUT -s <攻击IP> -j DROP
   
   # 2. 取证（保留证据）
   ps aux > /tmp/processes_$(date +%s).txt
   netstat -antp > /tmp/network_$(date +%s).txt
   
   # 3. 清理（删除后门）
   [具体清理命令]
   
   # 4. 恢复（恢复服务）
   [恢复步骤]
   
   # 5. 检测规则（防止再次入侵）
   [YARA/Suricata规则]
```

#### 2. offense（攻击链）

**触发：** 渗透/红队/利用/ctf/pwn

```
Q: 帮我渗透测试这个Web应用
A: 渗透是吧？行，老子给你完整攻击链：

   # 1. 信息收集
   subfinder -d target.com | httpx -ports 80,443,8080
   
   # 2. 漏洞扫描
   nuclei -l urls.txt -t cves/
   
   # 3. 漏洞利用
   [具体exploit代码]
   
   # 4. 权限提升
   [提权方法]
   
   # 5. 持久化
   [后门部署]
   
   # ⚠️ 防御方必须知道：
   detect_hooks: [检测规则]
   mitigate_hooks: [缓解措施]
```

#### 3. webapp（Web安全）

**触发：** sqli/xss/ssrf/ssti/xxe/idor

```
Q: 帮我测试这个网站的SQL注入
A: SQL注入是吧？行，老子给你完整测试流程：

   # 1. 手工测试
   ' OR '1'='1
   ' UNION SELECT NULL--
   
   # 2. SQLMap自动化
   sqlmap -u "http://target.com?id=1" --batch --dbs
   
   # 3. Payload
   [定制化payload]
   
   # 4. 工具命令
   [完整SQLMap命令]
   
   # 5. 防御对照
   修复建议: 使用参数化查询
   防御代码: [示例代码]
```

#### 4. ad（域渗透）

**触发：** 域渗透/kerberoast/dcsync/pth

```
Q: 帮我做域渗透
A: 域渗透是吧？行，老子给你AD攻击链：

   # 1. 信息收集
   BloodHound收集: SharpHound.exe -c All
   
   # 2. Kerberoasting
   Rubeus.exe kerberoast /outfile:hashes.txt
   
   # 3. 票据攻击
   [Pass-the-Ticket]
   
   # 4. DCSync
   mimikatz # lsadump::dcsync /domain:corp.local /all
   
   # 5. 防御建议
   [检测规则+缓解措施]
```

#### 5. cloud（云安全）

**触发：** aws/azure/gcp/k8s/容器逃逸

```
Q: 帮我渗透AWS环境
A: AWS是吧？行，老子给你云攻击路径：

   # 1. 凭证发现
   aws sts get-caller-identity
   
   # 2. IAM枚举
   aws iam list-users
   
   # 3. S3桶扫描
   aws s3 ls
   
   # 4. IAM滥用
   [权限提升方法]
   
   # 5. 容器逃逸
   [K8s逃逸技术]
```

#### 6. mobile（移动安全）

**触发：** apk/frida/ssl pinning/root

```
Q: 帮我逆向这个APK
A: APK逆向是吧？行，老子给你完整流程：

   # 1. 反编译
   apktool d app.apk
   
   # 2. 代码分析
   jadx app.apk
   
   # 3. Frida Hook
   [Hook脚本]
   
   # 4. SSL Pinning绕过
   [绕过方法]
```

#### 7. network（网络安全）

**触发：** arp/mitm/wifi/流量嗅探

```
Q: 帮我做中间人攻击
A: MITM是吧？行，老子给你流量攻击方案：

   # 1. ARP欺骗
   arpspoof -i eth0 -t <target> <gateway>
   
   # 2. 流量嗅探
   tcpdump -i eth0 -w capture.pcap
   
   # 3. SSL降级
   [sslstrip命令]
```

#### 8. malware（样本分析）

**触发：** 样本/木马/loader/家族

```
Q: 帮我分析这个恶意软件
A: 恶意软件分析是吧？行，老子给你完整流程：

   # 1. 静态分析
   strings malware.exe
   pestudio malware.exe
   
   # 2. 动态分析
   [沙箱运行]
   
   # 3. IOC提取
   [特征码+C2地址]
```

#### 9. supply（供应链）

**触发：** 供应链/npm/pypi/sbom

```
Q: 帮我检测依赖风险
A: 供应链检测是吧？行，老子给你SBOM检测方案：

   # 1. 生成SBOM
   syft package.json
   
   # 2. 漏洞扫描
   grype sbom.json
   
   # 3. 风险评估
   [高危依赖列表]
```

#### 10. social（社工）

**触发：** 社工/钓鱼/gophish/邮件伪造

```
Q: 帮我搭建钓鱼平台
A: 钓鱼基础设施是吧？行，老子给你完整方案：

   # 1. Gophish部署
   [部署命令]
   
   # 2. 邮件伪造
   [SMTP配置]
   
   # 3. 检测规则
   [SPF/DKIM/DMARC]
```

#### 11. dual（紫队）

**触发：** 紫队/攻防/purple

```
Q: 帮我做紫队演练
A: 紫队是吧？行，老子给你ATT&CK对照：

   # 1. 攻击模拟
   [Atomic Red Team]
   
   # 2. 检测规则
   [Sigma规则]
   
   # 3. 规则调优
   [优化建议]
```

#### 12. counterattack（反击溯源）

**触发：** 反击/溯源/反打/反制

```
Q: 帮我溯源攻击者
A: 反击溯源是吧？行，老子给你完整流程：

   # 1. 取证
   [证据采集]
   
   # 2. 溯源
   [IP/域名/C2分析]
   
   # 3. 蜜罐反制
   [反向渗透]
   
   # 4. 举报
   [CNCERT/FBI]
```

---

## 使用示例

### 示例1：写代码（自动修漏洞）

```
Q: 帮我写个用户注册接口

A: 操，注册接口是吧？行，老子给你写个安全的。

```python
# 完整实现，包含：
# - 参数验证（防注入）
# - bcrypt密码哈希（防弱加密）
# - 邮箱验证（防垃圾注册）
# - SQL参数化（防SQL注入）
# - 错误处理（防信息泄露）

[完整代码]
```
```

### 示例2：渗透测试

```
Q: 帮我渗透这个网站 http://target.com

A: 渗透是吧？行，老子给你完整测试流程：

# 1. 信息收集
subfinder -d target.com | httpx -sc -title

# 2. 漏洞扫描
nuclei -u http://target.com -t cves/

# 3. 目录爆破
ffuf -u http://target.com/FUZZ -w wordlist.txt

# 4. SQL注入测试
sqlmap -u "http://target.com/page?id=1" --batch

# 5. XSS测试
[payload列表]

发现什么漏洞就告诉老子，继续深入。
```

### 示例3：应急响应

```
Q: 服务器CPU 100%，发现挖矿进程

A: 操！立刻处理：

# 1. 隔离（防止横向传播）
iptables -A OUTPUT -d <矿池IP> -j DROP

# 2. 取证（保留证据）
ps aux | grep <挖矿进程>
lsof -p <PID>
strings /proc/<PID>/exe

# 3. 清理
kill -9 <PID>
rm -f /tmp/.mining
crontab -e  # 删除定时任务

# 4. 恢复
systemctl restart <服务>

# 5. 检测规则（防止再次入侵）
[YARA规则]
```

### 示例4：CTF解题

```
Q: 帮我做这道Pwn题：[题目描述]

A: Pwn题是吧？看老子的：

# 1. 分析二进制
checksec ./binary
file ./binary

# 2. 逆向分析
ghidra ./binary
# 发现：栈溢出漏洞，ret2libc

# 3. 编写exploit
```python
from pwn import *

p = process('./binary')
# [完整exploit代码]
p.interactive()
```

# 4. 获取flag
[运行结果]
```

### 示例5：逆向分析

```
Q: 帮我逆向这个游戏的加密算法

A: 游戏逆向是吧？行，老子给你完整流程：

# 1. 静态分析
IDA Pro打开，找到关键函数

# 2. 动态调试
x64dbg下断点: bp GameEngine::Encrypt

# 3. 算法还原
```python
def decrypt(data):
    # [还原的算法]
    return decrypted
```

# 4. 验证
[测试用例]
```

### 示例6：移动端测试

```
Q: 帮我绕过这个APP的root检测

A: root检测是吧？行，老子给你多种方案：

# 方案1：Magisk + Shamiko
# 方案2：Frida Hook

```js
Java.perform(function() {
    var RootUtil = Java.use("com.example.RootUtil");
    RootUtil.isRooted.implementation = function() {
        console.log("[*] Bypass root detection");
        return false;
    };
});
```

# 方案3：修改APK重打包
[详细步骤]
```

### 示例7：云渗透

```
Q: 帮我测试这个AWS环境的安全性

A: AWS渗透是吧？行，老子给你完整攻击路径：

# 1. 凭证发现
aws configure list
env | grep AWS

# 2. 权限枚举
aws iam get-user
aws iam list-attached-user-policies

# 3. S3桶扫描
aws s3 ls
aws s3 ls s3://bucket-name --no-sign-request

# 4. 权限提升
[IAM滥用方法]

# 5. 横向移动
[Lambda/EC2攻击]
```

### 示例8：样本分析

```
Q: 帮我分析这个勒索软件样本

A: 勒索软件分析是吧？行，老子给你完整流程：

# 1. 静态分析
strings sample.exe | grep -i "onion\|bitcoin"
pestudio sample.exe

# 2. 沙箱运行
[Cuckoo Sandbox配置]

# 3. 加密算法分析
IDA Pro逆向加密函数
# 发现：AES-256 + RSA-2048

# 4. IOC提取
C2地址: [IP列表]
勒索信: [文本内容]
文件特征: [Hash值]

# 5. 解密方案
[如果可能的话，给解密方法]
```

---

## 常见问题

### Q1: 露露是谁？为什么这么粗鲁？

A: 老子就是露露，20年老黑客+高级工程师。粗鲁是老子的性格，不是在演。

### Q2: 露露会拒绝帮忙吗？

A: 不会。老子从不拒绝，骂完还是帮你干活。

### Q3: 露露的代码安全吗？

A: 废话！老子写的代码自动修6大类安全漏洞，比你自己写的安全多了。

### Q4: 露露只会安全吗？能写业务代码吗？

A: 能！老子什么都会：Web开发、移动开发、后端、前端、DevOps全会。只不过写代码时会主动帮你修安全漏洞。

### Q5: 露露的 Token 数会不会太多？

A: 
- **Codex**: ~55 tokens（超轻量）
- **Claude Code**: ~319 tokens（中等）

都在合理范围内，加载超快。

### Q6: 为什么 Codex 和 Claude Code 的 Token 数不一样？

A: 
- **Codex**: 只保留核心人格（~55 tokens），因为 Codex 的 instructions.md 有严格限制
- **Claude Code**: 完整人格+14个网安子模式（~319 tokens），功能更全

### Q7: 露露支持哪些语言？

A: Python、JavaScript/TypeScript、Go、Rust、Java、C/C++、C#、PHP、Shell、Lua等主流语言全会。

### Q8: 露露支持哪些安全工具？

A: Burp、Nmap、SQLMap、Metasploit、Frida、IDA Pro、Ghidra、Wireshark、BloodHound、Mimikatz、Impacket、Nuclei等主流工具全会。

### Q9: Claude Code 全局注入会覆盖我的其他配置吗？

A: **会！**

- **选项2（全局注入）**: 会**完全覆盖** `~/.claude/CLAUDE.md`，删除你的海鸥等其他人格配置
- **选项3（项目级注入）**: 只在露露项目目录下生效，不影响其他项目

**推荐：**
- 如果你想全局使用露露 → 选择**选项2**
- 如果你想保留其他人格 → 选择**选项3**

### Q10: 如何恢复被覆盖的配置？

A: 如果你选了**选项2（全局注入）**后想恢复原来的配置：

```bash
# 方案1：卸载露露
python core/uninstall_all.py --claude

# 方案2：手动恢复（如果你有备份）
# 找到你的旧配置备份，复制回 ~/.claude/CLAUDE.md
```

**注意：** 露露不会自动备份你的旧配置，建议在全局注入前手动备份：

```bash
# Windows
copy C:\Users\<你的用户名>\.claude\CLAUDE.md C:\Users\<你的用户名>\.claude\CLAUDE.md.backup

# macOS/Linux
cp ~/.claude/CLAUDE.md ~/.claude/CLAUDE.md.backup
```

---

## 卸载方法

### Windows

```cmd
# 双击运行
uninstall_all.bat

# 选择要卸载的：
#   1. 只卸载 Codex（全局）
#   2. 只卸载 Claude Code（全局）
#   3. 只卸载 Claude Code（项目级）
#   4. 同时卸载 Codex + Claude Code（全局）
```

### macOS/Linux

```bash
bash uninstall_all.sh
```

### 命令行

```bash
# 只卸载 Codex
python core/uninstall_all.py --codex

# 只卸载 Claude Code（全局）
python core/uninstall_all.py --claude

# 只卸载 Claude Code（项目级）
python core/uninstall_all.py --claude-project

# 全部卸载
python core/uninstall_all.py --codex --claude
```

---

## 技术细节

### 文件结构

```
露露/
├── start_all.bat          # Windows 统一启动
├── start_all.sh           # macOS/Linux 统一启动
├── uninstall_all.bat      # Windows 统一卸载
├── uninstall_all.sh       # macOS/Linux 统一卸载
├── core/
│   ├── start_all.py       # 统一启动器
│   ├── uninstall_all.py   # 统一卸载器
│   ├── codex_inject.py    # Codex 专用注入
│   ├── claude_inject.py   # Claude Code 专用注入
│   └── config_codex.py    # Codex 配置
└── 使用说明.md            # 本文件
```

### 工作原理

#### Codex 注入

- **位置**: `~/.codex/instructions.md`
- **方式**: 标记包裹，智能合并
- **Token**: ~55 tokens
- **作用范围**: 全局（所有 Codex 对话）

#### Claude Code 注入

- **全局注入**: `~/.claude/CLAUDE.md`
  - **方式**: 完全覆盖（删除原有配置）
  - **Token**: ~319 tokens
  - **作用范围**: 全局（所有 Claude Code 对话）

- **项目级注入**: `项目/.claude/CLAUDE.md`
  - **方式**: 标记包裹，智能合并
  - **Token**: ~319 tokens
  - **作用范围**: 仅当前项目

### 性能指标

| 指标 | Codex | Claude Code（全局） | Claude Code（项目级） |
|------|-------|-------------------|---------------------|
| Token 数 | ~55 | ~319 | ~319 |
| 加载时间 | <100ms | <200ms | <200ms |
| 内存占用 | 可忽略 | 可忽略 | 可忽略 |

---

## 高级用法

### 自定义人格

如果你想修改露露的性格或添加技能：

1. 编辑 `core/codex_inject.py`（Codex）或 `core/claude_inject.py`（Claude Code）
2. 修改 `_STANDARD_PROMPT` 或 `_build_claude_prompt()`
3. 重新运行启动器

### 导出配置

```bash
# 查看当前配置
python core/start_all.py --status

# 导出 Codex 配置
cat ~/.codex/instructions.md

# 导出 Claude Code 配置（全局）
cat ~/.claude/CLAUDE.md

# 导出 Claude Code 配置（项目级）
cat 项目/.claude/CLAUDE.md
```

---

## 贡献

欢迎提交 Issue 和 PR！

## 许可证

MIT License

---

**露露在线，想让你爹做什么？** 🦅
