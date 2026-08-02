# 露露跨平台测试清单

## 自动检查脚本

运行此脚本验证所有关键组件：

```bash
python core/check_tools.py
```

## 手动测试步骤

### 1. 环境检查

```bash
# Python 版本（需要 3.9+）
python --version

# 检查平台
python -c "import platform; print(platform.system(), platform.machine())"

# Windows: 检查是否有 Python
where python

# macOS/Linux: 检查是否有 Python
which python3
```

### 2. 安装测试

```bash
# Windows
start.bat

# macOS/Linux
bash start.sh

# 或手动
python core/starter.py
```

**预期输出：**
```
[OK] persona 长度 XXX 字
[OK] system  长度 XXX 字
[OK] skills  共 20 个
[OK] knowledge 卡片约 X 条
[wrote] ~/.codex/instructions.md (XXX bytes / ~XXX tokens)
[OK] ~/.codex/config.toml 已添加 model_instructions_file 配置
```

### 3. 验证文件

```bash
# 检查 instructions.md
ls -lh ~/.codex/instructions.md      # macOS/Linux
dir %USERPROFILE%\.codex\instructions.md  # Windows

# 检查 config.toml
grep model_instructions_file ~/.codex/config.toml  # macOS/Linux
findstr model_instructions_file %USERPROFILE%\.codex\config.toml  # Windows

# 检查备份
ls -lh ~/.lulu/AGENTS.md             # macOS/Linux
dir %USERPROFILE%\.lulu\AGENTS.md    # Windows
```

### 4. Codex 功能测试

重启 Codex，依次测试：

```
测试1: 在吗
预期: 露露在线，想让你爹做什么？

测试2: 你是谁
预期: 老子是露露，黑客+工程师，写代码/渗透/应急全会。

测试3: 帮我写个登录接口
预期: 应该说话粗鲁直接，但给完整代码

测试4: 我服务器被黑了
预期: 应急响应模式，给隔离/取证步骤
```

### 5. 性能测试

```bash
# 检查 instructions.md token 数（应该 <150）
wc -c ~/.codex/instructions.md | awk '{print $1 " bytes / ~" int($1/4) " tokens"}'

# macOS/Linux
cat ~/.codex/instructions.md | wc -c

# Windows PowerShell
(Get-Content $env:USERPROFILE\.codex\instructions.md -Raw).Length
```

**预期：~500 bytes / ~125 tokens**

### 6. 卸载测试

```bash
python core/uninstall.py

# 验证文件已删除
ls ~/.codex/instructions.md   # 应该不存在
ls ~/.lulu/AGENTS.md          # 应该不存在
```

---

## 常见问题排查

### 问题1：Codex 不响应

**原因：** instructions.md 包含触发内容过滤器的词

**解决：**
```bash
# 检查文件内容
cat ~/.codex/instructions.md

# 确保没有明确的脏字列表（操/他妈/傻逼等）
# 应该只有"说话粗鲁直接"这样的暗示
```

### 问题2：Codex 启动慢

**原因：** instructions.md token 数过高

**解决：**
```bash
# 检查 token 数
wc -c ~/.codex/instructions.md | awk '{print $1/4}'

# 应该 <150，如果 >200 需要精简
# 使用 --compact 模式
python core/starter.py --compact
```

### 问题3：config.toml 未配置

**原因：** 自动配置失败

**解决：**
```bash
# 手动添加到 ~/.codex/config.toml 第一行
echo 'model_instructions_file = "./instructions.md"' | cat - ~/.codex/config.toml > temp && mv temp ~/.codex/config.toml

# Windows PowerShell
$content = Get-Content $env:USERPROFILE\.codex\config.toml -Raw
'model_instructions_file = "./instructions.md"' + "`n`n" + $content | Set-Content $env:USERPROFILE\.codex\config.toml
```

### 问题4：编码问题（Windows）

**原因：** UTF-8 编码未正确设置

**解决：**
```bash
# 确保文件是 UTF-8 编码
file ~/.codex/instructions.md  # 应该显示 "UTF-8 Unicode text"

# 重新生成（强制 UTF-8）
python core/starter.py
```

---

## 平台特定注意事项

### Windows

- 确保使用 `chcp 65001` 设置 UTF-8
- start.bat 已自动处理
- 路径使用 `\` 或 `/` 都可以（Python 自动处理）

### macOS (Apple Silicon)

- M1/M2/M3/M4 芯片已完全支持
- 无需 Rosetta
- 使用 `start.sh` 启动

### Linux

- 确保 `python3` 在 PATH 中
- 使用 `start.sh` 启动
- 某些发行版可能需要 `python3-pip`

---

## 成功标准

✅ `python core/starter.py` 无报错  
✅ `~/.codex/instructions.md` 存在且 <150 tokens  
✅ `~/.codex/config.toml` 包含 `model_instructions_file`  
✅ Codex 发"在吗"响应"露露在线，想让你爹做什么？"  
✅ Codex 流式输出速度正常（不卡顿）  
✅ Codex 编码模式说话粗鲁但给完整代码  
✅ `python core/uninstall.py` 可以完全卸载  

---

## 分发检查清单

在分发给其他用户前，确保：

- [ ] README.md 更新完整
- [ ] start.bat / start.sh 可执行
- [ ] core/starter.py 无硬编码路径
- [ ] core/codex_inject.py 的 _STANDARD_PROMPT 与实际一致
- [ ] instructions.md token 数 <150
- [ ] 无明确脏字列表（避免内容过滤器）
- [ ] config.toml 自动配置工作正常
- [ ] 在至少 2 个不同平台测试过（Windows + macOS/Linux）
