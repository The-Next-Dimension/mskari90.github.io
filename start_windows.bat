@echo off
setlocal
cd /d "%~dp0"

where py >nul 2>nul
if errorlevel 1 (
    echo Python was not found on PATH.
    echo Install Python 3 and ensure "py" is available before running this script again.
    pause
    exit /b 1
)

if not exist ".venv" (
    py -m venv .venv
)

call ".venv\Scripts\activate.bat"

python -m pip install --upgrade pip

if exist "requirements.txt" (
    python -m pip install -r requirements.txt
) else (
    echo requirements.txt was not found in the project root.
    pause
    exit /b 1
)

python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
pause
