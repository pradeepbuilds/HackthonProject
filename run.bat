@echo off
setlocal

REM Force working directory to this file's location
cd /d "%~dp0"

echo ===============================
echo Running Hackathon Project
echo ===============================

REM Use python via py launcher (most reliable)
py src\run.py --data_dir data --out results.csv

echo.
echo ===============================
echo Execution Finished
echo Check results.csv
echo ===============================
pause
