@echo off
setlocal
set "helper=%LOCALAPPDATA%\FastWallpaperSwitcher\.venv\Scripts\python.exe"
if exist "%helper%" (
    "%helper%" -I -B "%~dp0install.py" --install
) else (
    py -3.13 -V >nul 2>&1
    if errorlevel 1 (
        python -I -B "%~dp0install.py" --install
    ) else (
        py -3.13 -I -B "%~dp0install.py" --install
    )
)
set "result=%errorlevel%"
if not "%result%"=="0" echo Setup failed. Check the messages above.
pause
exit /b %result%
