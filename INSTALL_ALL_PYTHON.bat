@echo off
echo ============================================
echo   Installing ALL Python Dependencies
echo ============================================
echo.
cd /d "%~dp0\api"
echo Installing to Python 3.15...
py -m pip install -r requirements.txt
echo.
echo ============================================
echo   Installation Complete!
echo ============================================
echo.
echo Now run: START_BACKEND.bat
echo.
pause
