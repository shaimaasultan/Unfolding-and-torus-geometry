@echo off
setlocal
cd /d "%~dp0"
if exist "..\tmp\leancheck\lean-4.24.0-windows\bin\lake.exe" set "PATH=%CD%\..\tmp\leancheck\lean-4.24.0-windows\bin;%PATH%"
lake env lean ZetaLean.lean
exit /b %ERRORLEVEL%
