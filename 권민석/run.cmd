@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  py -3 -m venv .venv || goto fail
)
".venv\Scripts\python.exe" -c "import cv2,numpy" 2>nul
if errorlevel 1 (
  ".venv\Scripts\python.exe" -m pip install -r requirements.txt || goto fail
)
".venv\Scripts\python.exe" main.py
pause
exit /b
:fail
echo Setup failed. Check Python and your internet connection. See README.md.
pause
exit /b 1
