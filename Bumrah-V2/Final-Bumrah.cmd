@echo off
setlocal
title Bumrah V4 - local master
echo Corrected title spacing, feathered glow and audio peaks.
echo Keep this window open until the picture and audio checks finish.
"%LOCALAPPDATA%\Programs\Python\Python311\python.exe" -B "%~dp0Bumrah-Final.py"
if errorlevel 1 (
 echo See the message above before closing this window.
 pause
)
endlocal
