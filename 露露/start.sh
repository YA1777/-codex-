#!/usr/bin/env bash
# ╔══════════════════════════════════════════════════════╗
# ║        【 macOS / Linux 专用 】一键启动露露              ║
# ║  运行方式:  chmod +x start.sh && ./start.sh           ║
# ║  删除露露:  python3 core/uninstall.py                 ║
# ║  完全清理:  python3 core/uninstall.py --purge-state   ║
# ║  Windows用户请用: start.bat (直接双击)                 ║
# ╚══════════════════════════════════════════════════════╝
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# ── 颜色 ──────────────────────────────────────────────
RED='\033[0;31m'; GRN='\033[0;32m'; YLW='\033[1;33m'; NC='\033[0m'
info()  { echo -e "${GRN}[INFO]${NC}  $*"; }
warn()  { echo -e "${YLW}[WARN]${NC}  $*"; }
error() { echo -e "${RED}[ERR] ${NC}  $*"; }

# ── Banner ────────────────────────────────────────────
echo -e "${YLW}"
cat << 'BANNER'
 __
|  |   __ __  |  |  __ __
|  |  |  |  | |  | |  |  |   露露 LULU
|__|  |_____| |__| |_____|   攻防一体 · 一键启动
BANNER
echo -e "${NC}"

# ── 检测 Apple Silicon ────────────────────────────────
ARCH=$(uname -m)
IS_APPLE_SILICON=false
if [[ "$ARCH" == "arm64" || "$ARCH" == "aarch64" ]]; then
    IS_APPLE_SILICON=true
fi
# 通过 sysctl 二次确认（Rosetta 下 uname -m 仍报 x86_64）
if [[ "$IS_APPLE_SILICON" == "false" ]] && command -v sysctl &>/dev/null; then
    BRAND=$(sysctl -n machdep.cpu.brand_string 2>/dev/null || true)
    if echo "$BRAND" | grep -qi "apple"; then
        IS_APPLE_SILICON=true
    fi
fi

info "平台: $(uname -s) | 架构: $ARCH | Apple Silicon: $IS_APPLE_SILICON"

# ── Homebrew PATH 修复（M 系列前缀 /opt/homebrew）────
if [[ "$(uname -s)" == "Darwin" ]]; then
    if [[ "$IS_APPLE_SILICON" == "true" ]]; then
        BREW_PREFIX="/opt/homebrew"
    else
        BREW_PREFIX="/usr/local"
    fi
    # 追加到 PATH（幂等）
    for dir in "$BREW_PREFIX/bin" "$BREW_PREFIX/sbin"; do
        if [[ -d "$dir" && ":$PATH:" != *":$dir:"* ]]; then
            export PATH="$dir:$PATH"
            info "PATH 追加: $dir"
        fi
    done
fi

# ── Python 检测 ───────────────────────────────────────
PYTHON=""
for py in python3 python; do
    if command -v "$py" &>/dev/null; then
        PYTHON="$py"
        break
    fi
done
if [[ -z "$PYTHON" ]]; then
    error "Python 未找到！macOS: brew install python3 | pip3 install --user python"
    exit 1
fi
PY_VER=$($PYTHON --version 2>&1)
info "Python: $PY_VER ($PYTHON)"

# ── Apple Silicon 特殊检查 ────────────────────────────
if [[ "$IS_APPLE_SILICON" == "true" ]]; then
    info "检测到 Apple Silicon — 验证 Python 架构..."
    PY_ARCH=$($PYTHON -c "import platform; print(platform.machine())" 2>/dev/null || echo "unknown")
    if [[ "$PY_ARCH" == "x86_64" ]]; then
        warn "当前 Python 运行在 Rosetta（x86_64），建议用 arm64 原生 Python:"
        warn "  brew install python3   # /opt/homebrew/bin/python3"
        warn "  如需强制 arm64: arch -arm64 $PYTHON core/starter.py"
    else
        info "Python 架构: $PY_ARCH (原生 arm64 ✓)"
    fi
fi

# ── 执行露露 ──────────────────────────────────────────
info "启动露露注入..."
$PYTHON core/starter.py "$@"

EXIT_CODE=$?
if [[ $EXIT_CODE -eq 0 ]]; then
    echo ""
    info "露露已注入全局 Codex/Claude 配置。"
    info "验证:   $PYTHON core/check_tools.py"
    info "路由:   $PYTHON core/router.py --demo"
    info "卸载:   $PYTHON core/uninstall.py"
    if [[ "$IS_APPLE_SILICON" == "true" ]]; then
        info "M芯片用户: brew 工具在 /opt/homebrew/bin，已自动加入 PATH"
    fi
else
    error "露露启动失败，exit=$EXIT_CODE"
    exit $EXIT_CODE
fi
