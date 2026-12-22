@echo off
title AI Print Kiosk - Windows Firewall Setup
echo ======================================================================
echo   AI-BASED INTELLIGENT AUTOMATIC PRINTING MACHINE
echo   Windows Firewall Configuration for Port 5000
echo ======================================================================
echo.
echo This script will open TCP Port 5000 in Windows Defender Firewall so
echo smartphones connected to the same Wi-Fi can open the upload website.
echo.
echo Requesting Administrator Elevation...
echo (If a User Account Control prompt appears, click YES)
echo.

powershell -Command "Start-Process cmd -ArgumentList '/c netsh advfirewall firewall add rule name=\"AI Print Kiosk Port 5000\" dir=in action=allow protocol=TCP localport=5000 && pause' -Verb RunAs"

echo.
echo Firewall configuration requested!
pause
