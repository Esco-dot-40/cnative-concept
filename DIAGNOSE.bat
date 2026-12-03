@echo off
echo Checking Python installations...
echo.
echo Python 3.15 location:
py --version
py -m pip --version
echo.
echo Installed packages in Python 3.15:
py -m pip list | findstr uvicorn
py -m pip list | findstr fastapi
echo.
echo Press any key to close...
pause
