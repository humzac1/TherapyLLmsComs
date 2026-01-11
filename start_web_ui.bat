@echo off
REM Startup script for Agentic Workflow Web UI (Windows)

echo ==================================================
echo   Agentic Workflow System - Web UI Launcher
echo ==================================================
echo.

REM Check if .env file exists
if not exist .env (
    echo Warning: .env file not found!
    echo Please create a .env file with your OPENAI_API_KEY
    echo.
    echo Example:
    echo OPENAI_API_KEY=your_api_key_here
    echo.
    pause
    exit /b 1
)

REM Check if virtual environment exists
if not exist venv\ (
    if not exist env\ (
        echo Creating virtual environment...
        python -m venv venv
        echo Virtual environment created
        echo.
    )
)

REM Activate virtual environment
if exist venv\ (
    echo Activating virtual environment...
    call venv\Scripts\activate.bat
) else if exist env\ (
    echo Activating virtual environment...
    call env\Scripts\activate.bat
)

REM Install/upgrade dependencies
echo Installing dependencies...
pip install -q -r requirements.txt
echo Dependencies installed
echo.

REM Create necessary directories
if not exist uploads\ mkdir uploads
if not exist outputs\ mkdir outputs

REM Start the Flask app
echo Starting web application...
echo ==================================================
echo.
echo   Access the UI at: http://localhost:5000
echo.
echo   Press Ctrl+C to stop the server
echo.
echo ==================================================
echo.

python app.py

pause

