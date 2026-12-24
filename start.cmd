@echo off
cd /d "%~dp0"
where node >nul 2>nul || (echo Install Node.js 22 or newer first. & pause & exit /b 1)
if not exist .venv\Scripts\python.exe (
  py -3.12 -m venv .venv || python -m venv .venv || exit /b 1
)
.venv\Scripts\python.exe -m pip install -r requirements.txt || (pause & exit /b 1)
echo Once startup completes open http://127.0.0.1:8000
.venv\Scripts\python.exe app.py
pause
