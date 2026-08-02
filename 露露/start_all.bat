@echo off
chcp 65001 >nul
echo ========================================
echo 露露统一启动器 - Windows
echo ========================================
echo.
echo 请选择要启动的 AI：
echo   1. 只启动 Codex（全局）
echo   2. 只启动 Claude Code（全局）
echo   3. 只启动 Claude Code（项目级）
echo   4. 同时启动 Codex + Claude Code（全局，推荐）
echo   5. 查看当前状态
echo   6. 测试模式（不实际写入）
echo.
set /p choice="请输入选项（1-6）："

if "%choice%"=="1" (
    python core/start_all.py --codex
) else if "%choice%"=="2" (
    python core/start_all.py --claude
) else if "%choice%"=="3" (
    python core/start_all.py --claude-project
) else if "%choice%"=="4" (
    python core/start_all.py --codex --claude
) else if "%choice%"=="5" (
    python core/start_all.py --status
) else if "%choice%"=="6" (
    python core/start_all.py --codex --claude --dry-run
) else (
    echo 无效选项！
    pause
    exit /b 1
)

echo.
pause
