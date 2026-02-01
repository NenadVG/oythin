@echo off
REM NSlocker - Jednostavna instalacija
REM Ovaj skript automatski instalira sve potrebno

echo ====================================
echo NSlocker - Automatska Instalacija
echo ====================================
echo.

REM Proveri da li Python postoji
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [GRESKA] Python nije instaliran!
    echo.
    echo Molim vas:
    echo 1. Preuzmite Python sa: https://www.python.org/downloads/
    echo 2. Pri instalaciji OBAVEZNO cekirajte "Add Python to PATH"
    echo 3. Pokrenite ovu skriptu ponovo
    echo.
    pause
    exit /b 1
)

echo [OK] Python je instaliran!
python --version
echo.

REM Proveri pip
pip --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [GRESKA] pip nije dostupan!
    echo.
    echo Pokusavam da instaliram pip...
    python -m ensurepip --upgrade
    if %errorlevel% neq 0 (
        echo [GRESKA] Nije uspelo. Instalirajte Python ponovo.
        pause
        exit /b 1
    )
)

echo [OK] pip je dostupan!
pip --version
echo.

REM Instaliraj pakete
echo Instaliram potrebne pakete...
echo Ovo moze da potraje 2-5 minuta...
echo.

pip install PyQt6==6.6.1
if %errorlevel% neq 0 (
    echo [GRESKA] PyQt6 instalacija neuspela!
    pause
    exit /b 1
)
echo [OK] PyQt6 instaliran!

pip install WMI==1.5.1
if %errorlevel% neq 0 (
    echo [GRESKA] WMI instalacija neuspela!
    pause
    exit /b 1
)
echo [OK] WMI instaliran!

pip install pywin32==306
if %errorlevel% neq 0 (
    echo [GRESKA] pywin32 instalacija neuspela!
    pause
    exit /b 1
)
echo [OK] pywin32 instaliran!

pip install pyinstaller==6.3.0
if %errorlevel% neq 0 (
    echo [GRESKA] pyinstaller instalacija neuspela!
    pause
    exit /b 1
)
echo [OK] pyinstaller instaliran!

echo.
echo ====================================
echo INSTALACIJA ZAVRSENA!
echo ====================================
echo.
echo Sada mozete:
echo 1. Pokrenuti NSlocker: python nslocker.py
echo 2. Napraviti .exe: build.bat
echo.
echo NAPOMENA: NSlocker morate pokrenuti kao Administrator!
echo.
pause
