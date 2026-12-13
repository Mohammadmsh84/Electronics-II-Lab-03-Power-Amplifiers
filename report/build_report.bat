@echo off
cd /d "%~dp0"
lualatex -interaction=nonstopmode -halt-on-error Lab3_Report.tex
if errorlevel 1 exit /b %errorlevel%
lualatex -interaction=nonstopmode -halt-on-error Lab3_Report.tex
