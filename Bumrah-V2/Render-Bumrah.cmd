@echo off
setlocal
title Bumrah - Local video export
echo Bumrah ^| 1080 x 1920 ^| Original footage and motion graphics
echo This window will show frame progress. Please keep it open.
set "PY=%LOCALAPPDATA%\Programs\Python\Python311\python.exe"
if exist "%PY%" (
  "%PY%" -B "%~dp0Bumrah-Reel.py"
) else (
  py -3.11 -B "%~dp0Bumrah-Reel.py"
)
if errorlevel 1 (
 echo Render did not finish. Check the message above.
 pause
) else (
 echo The MP4 and review frames are ready in Bumrah-V2.
)
endlocal
