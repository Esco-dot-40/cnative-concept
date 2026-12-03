@echo off
echo Starting ClassicNative Backend...
echo.
cd /d "%~dp0\api"
py -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
pause
