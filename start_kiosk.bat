@echo off
title AI Print Kiosk Terminal
echo ======================================================================
echo   STARTING AI-BASED INTELLIGENT AUTOMATIC PRINTING MACHINE
echo ======================================================================
echo.

cd /d "%~dp0"

echo [1/2] Checking Python Virtual Environment...
if not exist "venv\Scripts\python.exe" (
    echo Error: Virtual environment not found in venv\
    pause
    exit /b 1
)

echo [2/2] Launching AI Print Kiosk with Mobile Cloud Tunnel...
venv\Scripts\python.exe manage.py runserver 5000
pause
