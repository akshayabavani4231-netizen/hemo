@echo off
echo 🏥 Welcome to HemoQueen - Advanced Hemoglobin Testing Platform
echo ============================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Error: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from https://python.org
    pause
    exit /b 1
)

echo ✅ Python found
echo.

REM Check if virtual environment exists
if not exist "venv" (
    echo 📝 Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo ❌ Error creating virtual environment
        pause
        exit /b 1
    )
)

REM Activate virtual environment
echo 🔄 Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo 📦 Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ❌ Error installing dependencies
    pause
    exit /b 1
)

echo ✅ Dependencies installed
echo.

REM Create .env file if it doesn't exist
if not exist ".env" (
    echo 📝 Creating .env file...
    echo SECRET_KEY=hemoqueen-secret-key-2024 > .env
    echo FLASK_ENV=development >> .env
)

echo 🚀 Starting HemoQueen...
echo.
echo 🌐 Backend will run at: http://localhost:5000
echo 📱 Frontend will open automatically
echo.
echo Press Ctrl+C to stop the server
echo.

REM Start the application
python start.py

pause
