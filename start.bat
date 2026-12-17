@echo off
cd /d "%~dp0"
echo === PharmaCare launcher ===
where python >nul 2>nul && (set PY=python) || (set PY=py)
if not exist venv (
  echo Creating virtual environment...
  %PY% -m venv venv
)
call venv\Scripts\activate.bat
echo Installing required packages (first run only)...
pip install -q -r requirements.txt
if errorlevel 1 (
  echo.
  echo Package install FAILED. Copy the message above and send it to Claude.
  pause
  exit /b 1
)
echo.
echo Starting server. Your browser will open in a few seconds.
echo Keep this window open while you use the app. Press Ctrl+C to stop.
start "" /b cmd /c "timeout /t 4 >nul & start http://127.0.0.1:5000"
python run.py
pause
