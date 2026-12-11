@echo off
setlocal EnableExtensions DisableDelayedExpansion
title Assset - GitHub Push V4
set "REPO=https://github.com/vuductho96/Assset.git"
set "TMPFILE=%TEMP%\assset_push_%RANDOM%_%RANDOM%.txt"
set "STEP=Open asset folder"
cd /d "%~dp0"
if errorlevel 1 goto fail
echo ===========================================
echo ASSSET - ONE CLICK PUSH V4
echo Folder: "%CD%"
echo Remote: %REPO%
echo PUBLIC repository - approved assets only.
echo ===========================================
echo.
set "STEP=Find Git"
echo [1/7] Checking Git...
git.exe --version
if errorlevel 1 goto fail
set "STEP=Initialize repository"
echo [2/7] Checking local repository...
if exist ".git" goto identity
git.exe init
if errorlevel 1 goto fail
:identity
set "STEP=Configure Git identity"
echo [3/7] Checking Git identity...
git.exe config --local --get user.name
if not errorlevel 1 goto email
git.exe config --local user.name "vuductho96"
if errorlevel 1 goto fail
:email
git.exe config --local --get user.email
if not errorlevel 1 goto remote
git.exe config --local user.email "112962875+vuductho96@users.noreply.github.com"
if errorlevel 1 goto fail
:remote
set "STEP=Check GitHub remote"
echo [4/7] Checking GitHub remote...
git.exe remote get-url origin > "%TMPFILE%" 2>nul
if not errorlevel 1 goto checkremote
git.exe remote add origin "%REPO%"
if errorlevel 1 goto fail
:checkremote
git.exe remote get-url origin > "%TMPFILE%"
if errorlevel 1 goto fail
set "REMOTE="
set /p "REMOTE=" < "%TMPFILE%"
if /i "%REMOTE%"=="%REPO%" goto checkpush
if /i "%REMOTE%"=="https://github.com/vuductho96/Assset" goto checkpush
if /i "%REMOTE%"=="git@github.com:vuductho96/Assset.git" goto checkpush
goto wrongremote
:checkpush
git.exe remote get-url --push --all origin > "%TMPFILE%"
if errorlevel 1 goto fail
set "REMOTE="
set /p "REMOTE=" < "%TMPFILE%"
rem Reject multiple push destinations.
set "SECOND="
for /f "usebackq skip=1 delims=" %%R in ("%TMPFILE%") do set "SECOND=%%R"
if defined SECOND goto wrongremote
if /i "%REMOTE%"=="%REPO%" goto branch
if /i "%REMOTE%"=="https://github.com/vuductho96/Assset" goto branch
if /i "%REMOTE%"=="git@github.com:vuductho96/Assset.git" goto branch
goto wrongremote
:branch
set "STEP=Check main branch"
echo [5/7] Checking branch...
git.exe symbolic-ref --short HEAD > "%TMPFILE%"
if errorlevel 1 goto fail
set "BRANCH="
set /p "BRANCH=" < "%TMPFILE%"
if "%BRANCH%"=="main" goto stage
git.exe rev-parse --verify HEAD >nul 2>&1
if not errorlevel 1 goto wrongbranch
git.exe symbolic-ref HEAD refs/heads/main
if errorlevel 1 goto fail
:stage
set "STEP=Stage and commit assets"
echo [6/7] Adding and committing assets...
git.exe add -A
if errorlevel 1 goto fail
git.exe diff --cached --quiet
if errorlevel 2 goto fail
if not errorlevel 1 goto nochange
git.exe commit -m "Update assets"
if errorlevel 1 goto fail
goto push
:nochange
echo No new changes to commit. Checking for pending commits...
:push
set "STEP=Push to GitHub"
echo [7/7] Pushing to GitHub...
git.exe push -u origin main
if errorlevel 1 goto fail
echo.
echo SUCCESS: Push completed.
goto done
:wrongremote
echo ERROR: origin is not exclusively the expected Assset repository.
git.exe remote -v
goto fail
:wrongbranch
echo ERROR: Existing branch is not main. No branch was overwritten.
git.exe status -sb
goto fail
:fail
echo.
echo FAILED at step: %STEP%
echo Read the Git error above. No force push was performed.
:done
if exist "%TMPFILE%" del /q "%TMPFILE%"
echo.
pause
endlocal
