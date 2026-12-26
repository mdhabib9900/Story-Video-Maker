@echo off
setlocal
echo Story Video Maker - Windows 7 32-bit setup
echo Install Node.js 12.22.12 (32-bit), Python 3.7.9 (32-bit), Chrome 109 and FFmpeg first.
where node >nul 2>nul || (echo Node.js not found on PATH & exit /b 1)
where python >nul 2>nul || (echo Python not found on PATH & exit /b 1)
node -v
python --version
echo Installing the small Node WebSocket dependency...
call npm install --production
if errorlevel 1 exit /b 1
echo Installing NumPy for 32-bit Python 3.7...
python -m pip install numpy==1.19.5
if errorlevel 1 exit /b 1
echo.
echo Setup dependencies installed. Now run:
echo python tools\video.py doctor
endlocal
