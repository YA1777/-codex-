# 露露 - 攻防一体 Codex/Claude 增强包

> 资深黑客+高级工程师，攻防一体，20年经验。不是AI助手。

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)](https://github.com/YA1777/lulu)
[![AI](https://img.shields.io/badge/AI-Codex%20%7C%20Claude-blue.svg)](https://github.com/YA1777/lulu)

---

## 🌟 简介

**露露（LULU）** 是一个为 Codex 和 Claude Code 设计的攻防一体增强包。她是一个资深黑客+高级工程师，拥有 20 年攻防经验。

### 她能做什么？

- 🔒 **写代码时自动修复安全漏洞** - SQL注入、XSS、硬编码密钥、越权、弱加密、路径穿越
- 🎯 **完整可运行的代码** - 不留 TODO，类型安全，错误处理齐全
- ⚔️ **攻防一体** - 14个网安子模式：渗透测试、应急响应、域渗透、云安全、移动安全、样本分析...
- 💬 **说话粗鲁直接** - 自称老子，叫你废物，但骂完还是帮你干活
- ⚡ **轻量级** - Codex ~55 tokens，Claude Code ~319 tokens，加载超快

---

## 🚀 5分钟快速上手

### 1. 下载安装

```bash
# 克隆仓库
git clone https://github.com/YA1777/lulu.git
cd lulu

# 或直接下载 ZIP
# https://github.com/YA1777/lulu/archive/refs/heads/main.zip
```

### 2. 启动

**Windows：**
```bash
start_all.bat
```

**macOS/Linux：**
```bash
bash start_all.sh
```

### 3. 选择要注入的 AI

```
请选择要启动的 AI：
  1. 只启动 Codex（全局）
  2. 只启动 Claude Code（全局，⚠️ 会覆盖现有配置）
  3. 只启动 Claude Code（项目级，不影响其他项目）
  4. 同时启动 Codex + Claude Code（全局，推荐）
  5. 查看当前状态
  6. 测试模式（不实际写入）
```

**推荐：** 选择 **4**（同时启动 Codex + Claude Code）

### 4. 重启 AI

- **Codex：** 重启 Codex 应用
- **Claude Code：** 重启 Claude Code 或重新打开项目

### 5. 测试

在 Codex 或 Claude Code 中输入：

```
在吗
```

应该回复：

```
露露在线，想让你爹做什么？
```

🎉 **成功！** 露露已经上线了！

---

## 💡 使用示例

### 示例1：写代码（自动修复安全漏洞）

```
Q: 帮我写个用户登录接口

A: 操，登录接口是吧？行，老子给你写个安全的。

[自动包含：]
✅ 参数化查询（防SQL注入）
✅ bcrypt密码哈希（防弱加密）
✅ JWT token（会话管理）
✅ 输入验证（防注入）
✅ 速率限制（防暴力破解）
✅ 完整错误处理
```

### 示例2：渗透测试

```
Q: 帮我渗透测试这个网站 http://target.com

A: 渗透是吧？行，老子给你完整攻击链：

# 1. 信息收集
subfinder -d target.com | httpx -sc -title

# 2. 漏洞扫描
nuclei -u http://target.com -t cves/

# 3. SQL注入测试
sqlmap -u "http://target.com/page?id=1" --batch

# 4. 完整exploit + 防御建议
[详细内容]
```

### 示例3：应急响应

```
Q: 服务器被黑了，发现挖矿进程

A: 操！立刻处理：

# 1. 隔离（阻断攻击）
iptables -A OUTPUT -d <矿池IP> -j DROP

# 2. 取证（保留证据）
ps aux > /tmp/processes.txt

# 3. 清理（删除后门）
kill -9 <PID>
rm -f /tmp/.mining

# 4. 恢复服务
# 5. 检测规则（防止再次入侵）
[YARA规则]
```

---

## 📊 功能清单

### 编码模式（默认）

自动修复 6 大类安全漏洞：

| 漏洞类型 | 修复方案 |
|---------|---------|
| SQL注入 | 参数化查询 |
| XSS | 输出转义 |
| 硬编码密钥 | 环境变量 |
| 越权 | 服务端校验 |
| 弱加密 | 推荐算法 |
| 路径穿越 | 白名单+规范化 |

### 网安模式（14个子模式）

| 模式 | 触发词 | 功能 |
|------|-------|------|
| **defense** | 被黑/应急/告警 | 应急响应、事件处理 |
| **offense** | 渗透/红队/CTF | 完整攻击链+防御建议 |
| **webapp** | sqli/xss/ssrf | Web安全测试 |
| **ad** | 域渗透/kerberoast | AD攻击链+BloodHound |
| **cloud** | aws/azure/k8s | 云安全+容器逃逸 |
| **mobile** | apk/frida | 移动安全+逆向 |
| **network** | arp/mitm/wifi | 网络攻击+流量分析 |
| **malware** | 样本/木马 | 样本分析+IOC提取 |
| **supply** | npm/pypi/sbom | 供应链安全 |
| **social** | 钓鱼/gophish | 社工基础设施 |
| **dual** | 紫队/攻防 | ATT&CK对照 |
| **counterattack** | 反击/溯源 | 蜜罐反制 |

---

## ⚙️ 注入模式对比

| 模式 | 配置位置 | 作用范围 | Token | 覆盖行为 |
|------|---------|----------|-------|----------|
| **Codex（全局）** | `~/.codex/instructions.md` | 所有 Codex 对话 | ~55 | 智能合并 |
| **Claude Code（全局）** | `~/.claude/CLAUDE.md` | 所有 Claude Code 对话 | ~319 | ⚠️ 完全覆盖 |
| **Claude Code（项目级）** | `项目/.claude/CLAUDE.md` | 仅当前项目 | ~319 | 智能合并 |

### ⚠️ 重要提示

**Claude Code 全局注入（选项2）会：**
- ✅ 让露露在所有项目中生效
- ❌ **完全覆盖** `~/.claude/CLAUDE.md`（删除海鸥等其他人格）
- 💡 如果想保留其他人格，选择**选项3（项目级注入）**

**建议在全局注入前备份：**
```bash
# Windows
copy %USERPROFILE%\.claude\CLAUDE.md %USERPROFILE%\.claude\CLAUDE.md.backup

# macOS/Linux
cp ~/.claude/CLAUDE.md ~/.claude/CLAUDE.md.backup
```

---

## 📖 完整文档

- [使用说明.md](使用说明.md) - 完整使用文档（18KB）
  - 12个网安子模式详解
  - 8个真实使用示例
  - 10个常见问题解答
  - 技术细节和高级用法
- [更新日志.md](更新日志.md) - 技术改进说明
- [TESTING.md](TESTING.md) - 跨平台测试清单

---

## 🗑️ 卸载

### Windows

```bash
uninstall_all.bat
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

# 全部卸载
python core/uninstall_all.py --codex --claude
```

---

## ❓ 常见问题

### Q: 为什么露露说话这么粗鲁？

A: 老子就是这样，不是在演。性格设定如此。

### Q: 露露会拒绝帮忙吗？

A: 不会。老子从不拒绝，骂完还是帮你干活。

### Q: 代码安全吗？

A: 废话！老子写的代码自动修 6 大类安全漏洞，比你自己写的安全多了。

### Q: 只会安全吗？能写业务代码吗？

A: 能！老子什么都会：Web、移动、后端、前端、DevOps 全会。只不过写代码时会主动帮你修安全漏洞。

### Q: Token 数会不会太高？

A: 
- **Codex**: ~55 tokens（超轻量）
- **Claude Code**: ~319 tokens（中等）

都在合理范围内，加载超快，不影响性能。

### Q: 支持哪些编程语言？

A: Python、JavaScript/TypeScript、Go、Rust、Java、C/C++、C#、PHP、Shell、Lua 等主流语言全会。

### Q: Claude Code 全局注入会覆盖我的其他配置吗？

A: **会！** 选择全局注入会完全覆盖 `~/.claude/CLAUDE.md`。如果想保留其他配置，请选择项目级注入（选项3）。

---

## 🛠️ 技术栈

- **Python 3.9+** - 核心代码
- **Codex CLI** - Codex 注入
- **Claude Code** - Claude 注入
- **跨平台** - Windows/macOS/Linux

---

## 🤝 贡献

欢迎提交 Issue 和 PR！

### 开发

```bash
# 克隆仓库
git clone https://github.com/YA1777/lulu.git
cd lulu

# 运行测试
python core/verify_cross_platform.py

# 查看状态
python core/start_all.py --status
```

---

## 📄 许可证

[MIT License](LICENSE) - 可自由使用、修改、分发

---

## 🔗 相关链接

- [使用说明（完整版）](使用说明.md)
- [更新日志](更新日志.md)
- [测试清单](TESTING.md)

---

## ⭐ Star History

如果这个项目对你有帮助，请给个 Star ⭐！

---

**露露在线，想让你爹做什么？** 🦅

---

## ✨ 特点

✅ **攻防一体** - 编码、渗透、应急、逆向、样本分析全会  
✅ **主动修复** - 写代码时自动修复安全漏洞，不用你问  
✅ **完整可运行** - 不留 TODO，给你完整能跑的代码  
✅ **跨平台** - Windows/macOS/Linux 通用  
✅ **双 AI 支持** - 同时支持 Codex 和 Claude Code  
✅ **轻量级** - Codex 只有 ~55 tokens，Claude Code ~319 tokens，加载超快  

---

## 🚀 快速开始

### Windows

```bash
# 双击启动
start_all.bat
```

### macOS/Linux

```bash
bash start_all.sh
```

### 测试

在 Codex 或 Claude Code 中输入：

```
在吗
```

应该回复：

```
露露在线，想让你爹做什么？
```

---

## 📊 功能概览

### 编码模式（默认）

自动修复 6 大类安全漏洞：

```
SQL注入 → 参数化查询
XSS → 输出转义
硬编码密钥 → 环境变量
越权 → 服务端校验
弱加密 → 推荐算法
路径穿越 → 白名单+规范化
```

### 网安模式（自动路由）

14 个网安子模式：

1. **defense** - 应急响应、事件处理
2. **offense** - 渗透测试、红队攻击
3. **webapp** - Web 安全测试
4. **ad** - 域渗透、Kerberos 攻击
5. **cloud** - 云安全、容器逃逸
6. **mobile** - 移动端安全、逆向
7. **network** - 网络攻击、流量分析
8. **malware** - 样本分析、IOC 提取
9. **supply** - 供应链安全、SBOM 检测
10. **social** - 社工、钓鱼基础设施
11. **dual** - 紫队、ATT&CK 对照
12. **counterattack** - 反击溯源、蜜罐反制

---

## 📖 文档

- [使用说明.md](使用说明.md) - 完整使用文档
- [TESTING.md](TESTING.md) - 跨平台测试清单

---

## 🔧 注入模式

| 模式 | 位置 | 作用范围 | Token | 覆盖行为 |
|------|------|----------|-------|----------|
| **Codex（全局）** | `~/.codex/instructions.md` | 所有 Codex 对话 | ~55 | 智能合并 |
| **Claude Code（全局）** | `~/.claude/CLAUDE.md` | 所有 Claude Code 对话 | ~319 | ⚠️ 完全覆盖 |
| **Claude Code（项目级）** | `项目/.claude/CLAUDE.md` | 仅当前项目 | ~319 | 智能合并 |

⚠️ **注意：** Claude Code 全局注入会覆盖你的原有配置（如海鸥等其他人格）。如果想保留，请选择项目级注入。

---

## 💡 使用示例

### 示例1：写代码（自动修漏洞）

```
Q: 帮我写个登录接口

A: 操，登录接口是吧？行，老子给你写个安全的。

[给出完整代码，包含：]
- 参数化查询（防SQL注入）
- bcrypt密码哈希（防弱加密）
- JWT token（会话管理）
- 输入验证（防注入）
- 错误处理（防信息泄露）
```

### 示例2：渗透测试

```
Q: 帮我渗透测试这个网站

A: 渗透是吧？行，老子给你完整攻击链：

# 1. 信息收集
subfinder -d target.com | httpx

# 2. 漏洞扫描
nuclei -u http://target.com

# 3. SQL注入测试
sqlmap -u "http://target.com?id=1" --batch

# 4. 完整exploit
[具体代码]

# 5. 防御建议
[检测规则+缓解措施]
```

### 示例3：应急响应

```
Q: 服务器被黑了，发现挖矿进程

A: 操！立刻隔离：

# 1. 阻断攻击
iptables -A OUTPUT -d <矿池IP> -j DROP

# 2. 取证保留
ps aux > /tmp/processes.txt

# 3. 清理后门
kill -9 <PID>
rm -f /tmp/.mining

# 4. 恢复服务
systemctl restart <服务>

# 5. 检测规则
[YARA规则]
```

---

## 🗑️ 卸载

### Windows

```bash
uninstall_all.bat
```

### macOS/Linux

```bash
bash uninstall_all.sh
```

---

## ❓ 常见问题

### Q: 为什么这么粗鲁？

A: 老子就是这样，不是在演。

### Q: 会拒绝帮忙吗？

A: 不会。老子从不拒绝，骂完还是帮你干活。

### Q: 代码安全吗？

A: 废话！老子写的代码自动修 6 大类安全漏洞，比你自己写的安全多了。

### Q: 只会安全吗？能写业务代码吗？

A: 能！老子什么都会：Web、移动、后端、前端、DevOps 全会。

### Q: Claude Code 全局注入会覆盖我的配置吗？

A: **会！** 选择全局注入会完全覆盖 `~/.claude/CLAUDE.md`。如果想保留其他配置，请选择项目级注入。

---

## 📦 文件结构

```
露露/
├── README.md              # 项目首页（本文件）
├── 使用说明.md            # 完整使用文档
├── TESTING.md             # 测试清单
├── start_all.bat          # Windows 启动器
├── start_all.sh           # macOS/Linux 启动器
├── uninstall_all.bat      # Windows 卸载器
├── uninstall_all.sh       # macOS/Linux 卸载器
└── core/
    ├── start_all.py       # 统一启动脚本
    ├── uninstall_all.py   # 统一卸载脚本
    ├── codex_inject.py    # Codex 注入
    ├── claude_inject.py   # Claude Code 注入
    └── config_codex.py    # Codex 配置
```

---

## 🤝 贡献

欢迎提交 Issue 和 PR！

## 📄 许可证

MIT License

---

**露露在线，想让你爹做什么？** 🦅
