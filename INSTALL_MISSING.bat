@echo off
echo Installing missing Python packages...
echo.
cd /d "%~dp0\api"
py -m pip install uvicorn[standard] pydantic-settings
echo.
echo Done! Now run START_BACKEND.bat
pause
