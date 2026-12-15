@echo off
setlocal
cd /d "%~dp0"
if exist "..\tmp\leancheck\lean-4.24.0-windows\bin\lake.exe" set "PATH=%CD%\..\tmp\leancheck\lean-4.24.0-windows\bin;%PATH%"
if not exist ".lake\build\lib\lean" mkdir ".lake\build\lib\lean"
lake env lean -o .lake/build/lib/lean/NormalizedEnergy.olean NormalizedEnergy.lean
if errorlevel 1 exit /b %ERRORLEVEL%
lake env lean -o .lake/build/lib/lean/ArithmeticGrowth.olean ArithmeticGrowth.lean
if errorlevel 1 exit /b %ERRORLEVEL%
lake env lean -o .lake/build/lib/lean/PrimeRefinement.olean PrimeRefinement.lean
if errorlevel 1 exit /b %ERRORLEVEL%
lake env lean -o .lake/build/lib/lean/PrimeCrossTerms.olean PrimeCrossTerms.lean
if errorlevel 1 exit /b %ERRORLEVEL%
lake env lean PrimeJoint.lean
if errorlevel 1 exit /b %ERRORLEVEL%
lake env lean ZetaLean.lean
exit /b %ERRORLEVEL%
