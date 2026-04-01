@echo off
reg add HKCU\Console /v VirtualTerminalLevel /t REG_DWORD /d 1 /f >nul 2>&1
chcp 65001 >nul
setlocal enabledelayedexpansion
for /f %%a in ('echo prompt $E^| cmd /Q') do set "ESC=%%a"

:: Colour codes using literal ESC
set "RESET=%ESC%[0m"
set "BOLD=%ESC%[1m"
set "CYAN=%ESC%[96m"
set "GREEN=%ESC%[92m"
set "YELLOW=%ESC%[93m"
set "RED=%ESC%[91m"

cls
echo.
echo %CYAN%%BOLD%  ╔══════════════════════════════════════╗%RESET%
echo %CYAN%%BOLD%  ║       NTU LOST AND FOUND SETUP       ║%RESET%
echo %CYAN%%BOLD%  ╚══════════════════════════════════════╝%RESET%
echo.

:: Step 1 - Create venv
echo %YELLOW%  [1/4]%RESET% Creating virtual environment...
call python -m venv .venv >nul 2>&1
if errorlevel 1 (
    echo %RED%  [✗] Failed to create virtual environment. Is Python installed?%RESET%
    pause & exit /b 1
)
echo %GREEN%  [✓] Virtual environment created.%RESET%
echo.

:: Step 2 - Activate venv
echo %YELLOW%  [2/4]%RESET% Activating virtual environment...
call .venv\Scripts\activate >nul 2>&1
if errorlevel 1 (
    echo %RED%  [✗] Failed to activate virtual environment.%RESET%
    pause & exit /b 1
)
echo %GREEN%  [✓] Virtual environment activated.%RESET%
echo.

:: Step 3 - Upgrade pip
echo %YELLOW%  [3/4]%RESET% Upgrading pip...
call python.exe -m pip install --upgrade pip >nul 2>&1
echo %GREEN%  [✓] pip upgraded.%RESET%
echo.

:: Step 4 - Install dependencies
echo %YELLOW%  [4/4]%RESET% Installing dependencies from requirements.txt...
call pip install -r requirements.txt >nul 2>&1
if errorlevel 1 (
    echo %RED%  [✗] Failed to install dependencies. Check requirements.txt.%RESET%
    pause & exit /b 1
)
echo %GREEN%  [✓] Dependencies installed.%RESET%
echo.

echo %CYAN%  ══════════════════════════════════════════%RESET%
echo %GREEN%%BOLD%  Setup complete! Run [run.bat] to start.%RESET%
echo %CYAN%  ══════════════════════════════════════════%RESET%
echo.
pause