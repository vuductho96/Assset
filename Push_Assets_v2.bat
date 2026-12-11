@echo off
setlocal EnableExtensions DisableDelayedExpansion
cd /d "%~dp0" || goto :fail
set "REPO=https://github.com/vuductho96/Assset.git"
set "BRANCH=main"
set "GIT_NAME=vuductho96"
set "GIT_EMAIL=112962875+vuductho96@users.noreply.github.com"
title ZOOMBURST - Push Assets to GitHub

echo ============================================
echo   ZOOMBURST - PUSH ASSETS TO GITHUB
echo ============================================
echo Folder: "%CD%"
echo Remote: %REPO%
echo.

where git >nul 2>&1
if errorlevel 1 (
    echo ERROR: Git is not installed or not in PATH.
    goto :fail
)

if not exist ".git" (
    git init -b %BRANCH% || goto :fail
)

echo Checking Git author identity...
git config --get user.name >nul 2>&1
if errorlevel 1 (
    git config --local user.name "%GIT_NAME%" || goto :fail
)
git config --get user.email >nul 2>&1
if errorlevel 1 (
    git config --local user.email "%GIT_EMAIL%" || goto :fail
)

set "REMOTE="
for /f "delims=" %%R in ('git remote get-url origin 2^>nul') do set "REMOTE=%%R"
if not defined REMOTE (
    git remote add origin "%REPO%" || goto :fail
) else (
    if /i not "%REMOTE%"=="%REPO%" if /i not "%REMOTE%"=="https://github.com/vuductho96/Assset" if /i not "%REMOTE%"=="git@github.com:vuductho96/Assset.git" (
        echo ERROR: Existing origin points to a different repository.
        goto :fail
    )
)

set "PUSHREMOTE="
for /f "delims=" %%R in ('git remote get-url --push origin 2^>nul') do set "PUSHREMOTE=%%R"
if /i not "%PUSHREMOTE%"=="%REPO%" if /i not "%PUSHREMOTE%"=="https://github.com/vuductho96/Assset" if /i not "%PUSHREMOTE%"=="git@github.com:vuductho96/Assset.git" (
    echo ERROR: Unexpected push URL.
    goto :fail
)

set "CURRENT="
for /f "delims=" %%B in ('git symbolic-ref --short HEAD 2^>nul') do set "CURRENT=%%B"
if not "%CURRENT%"=="%BRANCH%" (
    git rev-parse --verify HEAD >nul 2>&1
    if errorlevel 1 (
        if not defined CURRENT goto :fail
        git symbolic-ref HEAD refs/heads/main || goto :fail
    ) else (
        echo ERROR: Current branch is not main. Switch to main first.
        goto :fail
    )
)

echo [1/3] Staging changes...
git add -A || goto :fail

git diff --cached --quiet
if errorlevel 2 goto :fail
if errorlevel 1 (
    echo [2/3] Creating commit...
    git commit -m "Update assets" || goto :fail
) else (
    echo [2/3] No new changes to commit.
)

echo [3/3] Pushing to GitHub...
git push -u origin %BRANCH% || goto :fail

echo.
echo SUCCESS: Push completed.
pause
exit /b 0

:fail
echo.
echo FAILED: Check the Git error above. No force push was performed.
pause
exit /b 1
