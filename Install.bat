@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
echo === Duplicate Customers Finder - setup ===

set "PROPY=%LOCALAPPDATA%\Programs\ArcGIS\Pro\bin\Python\envs\arcgispro-py3\python.exe"
if not exist "%PROPY%" set "PROPY=%ProgramFiles%\ArcGIS\Pro\bin\Python\envs\arcgispro-py3\python.exe"
if not exist "%PROPY%" (
  echo [X] ArcGIS Pro Python not found. Install ArcGIS Pro first.
  pause & exit /b 1
)

echo Creating the ArcGIS Pro project...
"%PROPY%" make_project.py
if errorlevel 1 ( pause & exit /b 1 )

echo.
echo Done. Open "Duplicate Finder.aprx" - the tool is under Catalog ^> Toolboxes ^> DuplicateFinder.pyt
pause
