@echo off
REM SSO-Nexus AI - Production Execution Script
REM usage: run_production.bat [INPUT_FILE]

setlocal

REM --- CONFIGURATION ---
set PYTHON_EXE=C:\Path\To\Python\python.exe
set NEXUS_ROOT=%~dp0
set LOG_DIR=%NEXUS_ROOT%logs
set INPUT_DIR=\\10.0.0.5\sapiens_export\
set ARCHIVE_DIR=%NEXUS_ROOT%archive

if not exist "%LOG_DIR%" mkdir "%LOG_DIR%"

echo ========================================================
echo SSO-NEXUS AI - PRODUCTION RUN
echo Date: %DATE% Time: %TIME%
echo ========================================================

REM 1. Check for Input
if "%~1"=="" (
    echo [INFO] No specific file provided, checking Staging Area...
    REM In real scenario, loop through files in INPUT_DIR
    set TARGET_FILE=%NEXUS_ROOT%data\legacy_sapiens_mock.txt
) else (
    set TARGET_FILE=%~1
)

if not exist "%TARGET_FILE%" (
    echo [ERROR] Input file not found: %TARGET_FILE%
    goto :ERROR
)

echo [STATUS] Processing file: %TARGET_FILE%

REM 2. Execute AI Engine
"%PYTHON_EXE%" "%NEXUS_ROOT%main.py" > "%LOG_DIR%\audit_%DATE:~10,4%%DATE:~4,2%%DATE:~7,2%.log" 2>&1

if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] AI Engine failed. Check logs.
    goto :ERROR
)

echo [SUCCESS] Processing complete.
echo [INFO] Audit log saved to: %LOG_DIR%

REM 3. Archive Processed File (Mock operation)
REM move "%TARGET_FILE%" "%ARCHIVE_DIR%"

goto :EOF

:ERROR
echo [FATAL] Process terminated with errors.
exit /b 1
