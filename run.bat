@echo off
echo.
echo ========================================
echo   Starting BrandCraft Application
echo ========================================
echo.

REM Check if .env exists
if not exist "backend\.env" (
    echo WARNING: .env file not found!
    echo.
    echo Please copy .env.example to .env and add your API keys
    echo.
    echo Run: copy backend\.env.example backend\.env
    echo Then edit backend\.env with your API keys
    pause
    exit /b 1
)

REM Check if virtual environment exists
if not exist "backend\venv" (
    echo Creating virtual environment...
    cd backend
    python -m venv venv
    cd ..
)

REM Activate virtual environment
echo Installing dependencies...
cd backend
call venv\Scripts\activate.bat

REM Install dependencies quietly
pip install -r requirements.txt >nul 2>&1

REM Run the application
echo.
echo ========================================
echo   BrandCraft Server Starting
echo ========================================
echo.
echo Application available at: http://localhost:8000
echo.
echo Press Ctrl+C to stop the server
echo.

python main.py
