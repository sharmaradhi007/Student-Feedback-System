@echo off
REM Student Feedback System - Windows Launcher
REM This script starts the application easily

echo.
echo ================================================================
echo   Student Feedback System - Windows Launcher
echo ================================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH!
    echo.
    echo Please install Python 3.6+ from: https://www.python.org
    echo Make sure to check "Add Python to PATH" during installation.
    echo.
    pause
    exit /b 1
)

echo   ✓ Python found!
echo.
echo   Starting Student Feedback System...
echo.

REM Change to the script directory
cd /d "%~dp0"

REM Run the application
python app.py

REM If we get here, the server stopped
echo.
echo ================================================================
echo   Server stopped. You can close this window.
echo ================================================================
pause
