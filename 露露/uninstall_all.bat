@echo off
chcp 65001 >nul
echo ========================================
echo 露露统一卸载器 - Windows
echo ========================================
echo.
echo 请选择要卸载的 AI：
echo   1. 只卸载 Codex（全局）
echo   2. 只卸载 Claude Code（全局）
echo   3. 只卸载 Claude Code（项目级）
echo   4. 同时卸载 Codex + Claude Code（全局）
echo   5. 取消
echo.
set /p choice="请输入选项（1-5）："

if "%choice%"=="1" (
    python core/uninstall_all.py --codex
) else if "%choice%"=="2" (
    python core/uninstall_all.py --claude
) else if "%choice%"=="3" (
    python core/uninstall_all.py --claude-project
) else if "%choice%"=="4" (
    python core/uninstall_all.py --codex --claude
) else if "%choice%"=="5" (
    echo 已取消卸载
    pause
    exit /b 0
) else (
    echo 无效选项！
    pause
    exit /b 1
)

echo.
pause
