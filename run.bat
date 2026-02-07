@echo off
REM Student Feedback System - Windows Launcher
REM This script starts the application easily

echo.
echo ================================================================
echo   Student Feedback System - Windows Launcher
echo ================================================================
echo.

REM Use full path to Python
set PYTHON_PATH=C:\Python314\python.exe

REM Check if Python exists
if not exist "%PYTHON_PATH%" (
    echo ERROR: Python not found at %PYTHON_PATH%!
    echo.
    pause
    exit /b 1
)

echo   ✓ Python found at %PYTHON_PATH%!
echo.
echo   Starting Student Feedback System...
echo.

REM Change to the script directory
cd /d "%~dp0"

REM Run the application
"%PYTHON_PATH%" app.py

REM If we get here, the server stopped
echo.
echo ================================================================
echo   Server stopped. You can close this window.
echo ================================================================
pause
