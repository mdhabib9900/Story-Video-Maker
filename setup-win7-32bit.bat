@echo off
setlocal
echo Story Video Maker - Windows 7 32-bit (NexAgentAI in-app renderer)
where node >nul 2>nul || (echo Node.js 12 helper runtime not found on PATH. & exit /b 1)
where python >nul 2>nul || (echo Python 3.7.9 32-bit not found on PATH. & exit /b 1)
where ffmpeg >nul 2>nul || (echo FFmpeg not found on PATH. & exit /b 1)
where ffprobe >nul 2>nul || (echo FFprobe not found on PATH. & exit /b 1)
node --version
python --version
echo No npm install, NumPy, Chrome, ChromeDriver, or cloud setup is required.
echo Rendering is performed by NexAgentAI's built-in make_motion_video tool.
echo Run: python .nexagent\runtime-skills\story-video-maker\tools\video.py doctor
endlocal
