@echo off
REM NSlocker Build Script
REM This script builds NSlocker into a single executable file

echo ================================
echo NSlocker Build Script
echo ================================
echo.

echo Installing dependencies...
pip install -r requirements.txt
echo.

echo Building NSlocker executable...
pyinstaller --onefile ^
    --windowed ^
    --name NSlocker ^
    --icon=NONE ^
    --add-data "config.json;." ^
    --hidden-import=WMI ^
    --hidden-import=win32com ^
    --hidden-import=pywintypes ^
    nslocker.py

echo.
echo ================================
echo Build complete!
echo Executable location: dist\NSlocker.exe
echo ================================
pause
