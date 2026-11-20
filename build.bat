@echo off
rem Build the World Models series (six volumes) or a single volume.
rem Usage:
rem   build.bat              build every volume
rem   build.bat intro        build one volume (intro/foundations/latent/video/jepa/spatial)
rem   build.bat figures      redraw every figure
rem   build.bat covers       regenerate covers
rem   build.bat list         list volumes
setlocal enabledelayedexpansion
chcp 936 >nul
cd /d "%~dp0"

set "PYEXE=C:\Users\Administrator\AppData\Local\Programs\Python\Python312\python.exe"
if not exist "%PYEXE%" set "PYEXE=python"

"%PYEXE%" -c "import markdown, pymupdf, playwright, PIL, matplotlib, numpy" 2>nul
if errorlevel 1 (
  echo [*] Installing dependencies...
  "%PYEXE%" -m pip install -r books\build\requirements.txt
  "%PYEXE%" -m playwright install chromium
)

set "TARGET=%~1"
if "%TARGET%"=="" goto all
if /i "%TARGET%"=="all" goto all
if /i "%TARGET%"=="list" goto list
if /i "%TARGET%"=="figures" goto figures
if /i "%TARGET%"=="covers" goto covers
goto one

:list
"%PYEXE%" books\build\build.py --list
goto end

:figures
for %%B in (intro foundations latent video jepa spatial) do (
  if exist "books\%%B\code" (
    for /d %%D in (books\%%B\code\ch*) do (
      for %%F in ("%%D\fig_*.py") do (
        echo [*] figures: %%F
        "%PYEXE%" "%%F"
      )
    )
  )
)
goto end

:covers
"%PYEXE%" books\build\make_covers.py || goto err
goto end

:all
"%PYEXE%" books\build\gen_appendix.py || goto err
"%PYEXE%" books\build\build.py --all || goto err
goto end

:one
"%PYEXE%" books\build\gen_appendix.py --book %TARGET% || goto err
"%PYEXE%" books\build\build.py --book %TARGET% || goto err
goto end

:err
echo.
echo [!] Build failed. See the messages above.
pause
exit /b 1

:end
echo.
echo [OK] PDF files are in output\
pause
