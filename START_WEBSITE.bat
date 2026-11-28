@echo off
cd /d "%~dp0"
echo Opening The Rohitha Mystery...
where py >nul 2>&1
if not errorlevel 1 (py -3 serve_site.py) else (python serve_site.py)
pause
