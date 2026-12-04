@echo off
chcp 65001 >nul
setlocal

title wechat-bill-ocr
cd /d "%~dp0"

echo.
echo  ========================================
echo    wechat-bill-ocr
echo  ========================================
echo.

set "VENV_PY=.venv\Scripts\python.exe"
set "PYTHON_CMD="

where uv >nul 2>&1
if not errorlevel 1 (
    echo [OK] uv found, syncing dependencies from uv.lock...
    uv sync
    if errorlevel 1 (
        echo [ERROR] uv sync failed
        pause
        exit /b 1
    )
)

if exist "%VENV_PY%" (
    echo [OK] using .venv
    set "PYTHON_CMD=%VENV_PY%"
) else (
    python --version >nul 2>&1
    if errorlevel 1 (
        echo [ERROR] no .venv found, and no system Python.
        echo.
        echo Please install Python 3.11+ or uv, then retry.
        echo.
        pause
        exit /b 1
    )
    echo [WARN] .venv not available, using system Python
    echo Suggest: install uv, then run: uv sync
    set "PYTHON_CMD=python"
)

for /f "tokens=*" %%i in ('"%PYTHON_CMD%" --version 2^>^&1') do echo [OK] %%i

echo.
echo Checking install...
"%PYTHON_CMD%" -c "import wechat_bill" >nul 2>&1
if errorlevel 1 (
    echo Installing dependencies with pip...
    "%PYTHON_CMD%" -m pip install -e .
    if errorlevel 1 (
        echo [ERROR] install failed
        pause
        exit /b 1
    )
    echo [OK] installed
) else (
    echo [OK] package ready
)

echo.
echo Checking adb devices...
adb devices >nul 2>&1
if errorlevel 1 (
    echo [WARN] adb not found in PATH
) else (
    adb devices -l
)

echo.
"%PYTHON_CMD%" scripts\launcher.py

endlocal
