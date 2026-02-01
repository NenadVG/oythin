@echo off
REM NSlocker Uninstall Script
REM This script removes NSlocker from Windows startup

echo ================================
echo NSlocker Uninstall
echo ================================
echo.

set "STARTUP_NAME=NSlocker"

echo Removing NSlocker from Windows startup...
echo.

REM Remove startup registry entry
reg delete "HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Run" /v "%STARTUP_NAME%" /f

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ================================
    echo SUCCESS!
    echo NSlocker has been removed from Windows startup.
    echo.
    echo To completely uninstall NSlocker:
    echo 1. Close NSlocker if it's running
    echo 2. Delete the NSlocker folder
    echo 3. Delete config.json if you want to remove all data
    echo ================================
) else (
    echo.
    echo ================================
    echo NOTE
    echo NSlocker was not found in startup registry.
    echo It may have been already removed.
    echo ================================
)

echo.
pause
