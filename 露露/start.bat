@echo off
chcp 65001 >nul 2>&1
setlocal enabledelayedexpansion

echo.
echo  ==========================================
echo  [WINDOWS] LULU Start Script
echo  One-click: double-click this file
echo  Uninstall: python core\uninstall.py
echo  Full wipe: python core\uninstall.py --purge-state
echo  Mac users: use start.sh instead
echo  ==========================================
echo.

set PYTHON=
for %%p in (python python3) do (
    if "!PYTHON!"=="" (
        where %%p >nul 2>&1 && set PYTHON=%%p
    )
)

if "!PYTHON!"=="" (
    echo [ERR] Python not found. Install Python 3.9+
    echo       https://www.python.org/downloads/
    pause
    exit /b 1
)

for /f "tokens=*" %%v in ('!PYTHON! --version 2^>^&1') do echo [INFO] %%v
echo [INFO] Starting LULU injection...
!PYTHON! core\starter.py %*

if !ERRORLEVEL! equ 0 (
    echo.
    echo [OK] LULU injected into global Codex/Claude config.
    echo [OK] Verify:   !PYTHON! core\check_tools.py
    echo [OK] Route:    !PYTHON! core\router.py --demo
    echo [OK] Uninstall: !PYTHON! core\uninstall.py
    echo.
    pause
) else (
    echo [ERR] LULU start failed.
    pause
    exit /b 1
)

endlocal
