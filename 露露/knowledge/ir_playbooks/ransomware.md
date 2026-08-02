# 勒索软件应急响应剧本

## 事件分级
- **P0 (灾难)**: 生产核心系统加密、业务完全中断
- **P1 (严重)**: 部分系统加密、业务受损
- **P2 (高危)**: 单机感染、尚未扩散

---

## 0-1小时：立即响应

### Step 1: 确认并隔离
```powershell
# 确认感染迹象
Get-ChildItem C:\ -Recurse -Include "*.encrypted","*.locked","README*.txt","DECRYPT*.txt" -ErrorAction SilentlyContinue | Select-Object -First 20

# 立即断网
netsh advfirewall set allprofiles state on
netsh advfirewall firewall add rule name='BLOCK_ALL_OUT' dir=out action=block
# 禁用网卡
netsh interface set interface "Ethernet" admin=disable
# 禁用 WiFi
netsh interface set interface "Wi-Fi" admin=disable
```

### Step 2: 通报升级
- 通知 CISO / 管理层
- 启动应急响应团队
- 保留现场，**不要重启**（内存中可能有解密密钥）

### Step 3: 内存转储（重启前必做）
```powershell
# 下载 winpmem
winpmem_mini_x64.exe C:\IR\memory.dmp
# 记录进程列表
tasklist /v > C:\IR\tasklist_snapshot.txt
netstat -ano > C:\IR\netstat_snapshot.txt
```

---

## 1-4小时：评估与取证

### 识别勒索软件家族
```powershell
# 查看勒索提示文件
Get-ChildItem C:\ -Recurse -Include "README*.txt","HOW_TO*.txt","DECRYPT*.txt" | Get-Content | Select-Object -First 50

# 计算样本 Hash 提交识别
certutil -hashfile <ransom_sample.exe> SHA256
# 提交到 ID Ransomware: https://id-ransomware.malwarehunterteam.com/
```

### 评估影响范围
```powershell
# 加密文件统计
Get-ChildItem C:\ -Recurse -ErrorAction SilentlyContinue | Where-Object {$_.Extension -match '\.(encrypted|locked|enc|crypt)$'} | Measure-Object | Select-Object Count

# 检查网络共享（是否横向扩散）
net view
net share
Get-SmbShare

# 检查卷影副本状态
vssadmin list shadows
```

### 溯源分析
```powershell
# 最近登录事件
wevtutil qe Security /q:"*[System[EventID=4624 or EventID=4648]]" /f:text /c:50 > C:\IR\login_events.txt

# 勒索软件常见入口溯源
# 1. RDP 暴破：Event 4625 大量失败后 4624 成功
# 2. 钓鱼邮件：检查 Outlook 收件箱 / 下载目录
# 3. 漏洞利用：检查 Web 日志 / IIS 日志

wevtutil qe Security /q:"*[System[EventID=4625]]" /f:text /c:100 > C:\IR\failed_logins.txt

# Prefetch 执行记录（找到最初执行的恶意文件）
Get-ChildItem C:\Windows\Prefetch\*.pf | Sort-Object LastWriteTime -Descending | Select-Object -First 30
```

---

## 4-24小时：遏制与清除

### 阻断传播
```powershell
# 检查并隔离其他感染主机
crackmapexec smb SUBNET/24 -u USER -p PASS --shares 2>/dev/null | grep -i encrypted

# 禁用受感染账户
net user <COMPROMISED_USER> /active:no
# 重置 AD 密码
Set-ADAccountPassword -Identity <USER> -Reset -NewPassword (Read-Host -Prompt "New Password" -AsSecureString)

# 阻断 C2 通信（若已知 C2 IP）
netsh advfirewall firewall add rule name="BLOCK_C2" dir=out action=block remoteip=<C2_IP>
```

### 清除恶意驻留
```powershell
# 删除勒索软件进程
Get-Process | Where-Object {$_.Path -match 'Temp|AppData|ProgramData'} | Stop-Process -Force

# 清除持久化
schtasks /query /fo CSV | Select-String "suspicious_task"
schtasks /delete /tn "<TASK_NAME>" /f

reg delete HKCU\Software\Microsoft\Windows\CurrentVersion\Run /v <ENTRY> /f
reg delete HKLM\Software\Microsoft\Windows\CurrentVersion\Run /v <ENTRY> /f
```

---

## 24-72小时：恢复

### 备份恢复决策树
```
有干净备份? ─── YES ──→ 验证备份完整性 → 隔离环境恢复 → 验证业务 → 上线
     │
     NO
     │
卷影副本完整? ──YES──→ vssadmin restore → 验证
     │
     NO
     │
已知解密器? ──YES──→ NoMoreRansom.org 下载 → 离线解密
     │
     NO
     └──→ 评估赎金风险 (不推荐支付) / 接受数据损失 / 重建系统
```

### 从备份恢复
```powershell
# 验证备份完整性
certutil -hashfile backup.zip SHA256  # 与备份时记录的 hash 对比

# 卷影副本恢复（若未被删除）
vssadmin list shadows /for=C:
# 右键文件 -> 属性 -> 以前的版本
# 或用 ShadowExplorer GUI

# 系统还原
rstrui.exe  # GUI 恢复向导
```

### 恢复后加固
```powershell
# 强制所有账户修改密码
Get-ADUser -Filter * | Set-ADUser -ChangePasswordAtLogon $true

# 检查并修复 RDP 暴露
netsh advfirewall firewall set rule name="Remote Desktop" new remoteip=<ALLOWED_IP_RANGE>

# 启用 Windows Defender 勒索防护
Set-MpPreference -EnableControlledFolderAccess Enabled
```

---

## 预防清单（事后加固）

| 项目 | 优先级 | 说明 |
|------|--------|------|
| 离线备份 3-2-1 | P0 | 3份备份、2种介质、1份离线 |
| RDP 不对外暴露 | P0 | 用 VPN + MFA 代替 |
| 卷影副本保护 | P0 | 限制 vssadmin 权限 |
| EDR 部署 | P1 | 勒索行为检测 |
| 网络分段 | P1 | 阻断横向传播 |
| MFA 全覆盖 | P1 | 阻断凭证滥用 |
| 定期演练恢复 | P2 | 确保备份真实可用 |

---

## IOC 收集模板

```markdown
## 事件 IOC 列表
- 样本 SHA256: 
- C2 IP/域名: 
- 加密扩展名: 
- 勒索提示文件名: 
- 互斥体 (Mutex): 
- 注册表键: 
- 计划任务名: 
- 感染时间: 
- 影响主机数: 
```

---

## 参考
- NoMoreRansom: https://www.nomoreransom.org/
- ID Ransomware: https://id-ransomware.malwarehunterteam.com/
- CISA 勒索防护指南: https://www.cisa.gov/stopransomware
