@echo off
REM NSlocker Startup Registration Script
REM This script adds NSlocker to Windows startup

echo ================================
echo NSlocker Startup Registration
echo ================================
echo.

set "APP_PATH=%~dp0NSlocker.exe"
set "STARTUP_NAME=NSlocker"

echo Registering NSlocker for Windows startup...
echo Application Path: %APP_PATH%
echo.

REM Create startup registry entry
reg add "HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Run" /v "%STARTUP_NAME%" /t REG_SZ /d "\"%APP_PATH%\"" /f

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ================================
    echo SUCCESS!
    echo NSlocker has been registered to start with Windows.
    echo ================================
) else (
    echo.
    echo ================================
    echo ERROR!
    echo Failed to register startup.
    echo Please run this script as Administrator.
    echo ================================
)

echo.
pause
