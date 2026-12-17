@echo off
setlocal
set "helper=%LOCALAPPDATA%\FastWallpaperSwitcher\.venv\Scripts\python.exe"
if exist "%helper%" goto existing
for %%V in (3.13 3.12 3.11) do (
    py -%%V -I -B -c "import sys; sys.exit(sys.maxsize <= 2**32)" >nul 2>&1
    if not errorlevel 1 (
        py -%%V -I -B "%~dp0install.py" --install
        goto done
    )
)
python -I -B -c "import sys; sys.exit(not (3,11) <= sys.version_info[:2] <= (3,13) or sys.maxsize <= 2**32)" >nul 2>&1
if errorlevel 1 (
    echo Install 64-bit Python 3.13 from python.org and run setup again.
    pause
    exit /b 1
)
python -I -B "%~dp0install.py" --install
goto done
:existing
"%helper%" -I -B "%~dp0install.py" --install
:done
set "result=%errorlevel%"
if not "%result%"=="0" echo Setup stopped. Check the messages above.
pause
exit /b %result%
