@echo off
echo ========================================
echo  AZ-900 Mock Test Platform
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org
    pause
    exit /b 1
)

echo Installing dependencies...
pip install -r requirements.txt

if %errorlevel% neq 0 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo Parsing questions data...
python parse_questions.py

if %errorlevel% neq 0 (
    echo ERROR: Failed to parse questions
    pause
    exit /b 1
)

echo.
echo ========================================
echo Starting AZ-900 Mock Test Platform...
echo The app will open in your browser
echo Press Ctrl+C to stop the server
echo ========================================
echo.

streamlit run app.py
pause
