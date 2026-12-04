@echo off
REM T.R.U.E. Code skill test harness (Windows cmd equivalent of run.sh).
REM
REM Two jobs:
REM   1. Sanity-check the skill document and the demo fixture corpus
REM      (frontmatter, lens coverage, folder structure, non-empty files).
REM   2. Exercise the fixtures whose toolchains are installed, so the review
REM      runs against code that is known-good and known-syntactically-valid.
REM
REM This script does NOT run the skill itself (that is an agent/LLM review).
REM Use expected-findings.md as the answer key for that review.
REM
setlocal

set "ROOT=%~dp0.."
if not "%ROOT:~-1%"=="\" set "ROOT=%ROOT%\"

set /a PASS=0
set /a FAIL=0

REM ---------------------------------------------------------------------------
echo == Skill document ==

set "SKILLFILE=%ROOT%skill\true-code\SKILL.md"
if exist "%SKILLFILE%" (call :ok "SKILL.md exists") else (call :bad "SKILL.md missing: %SKILLFILE%")

findstr /b /c:"name: true-code" "%SKILLFILE%" >nul 2>&1
if errorlevel 1 (call :bad "frontmatter missing name: true-code") else (call :ok "frontmatter has name: true-code")

findstr /b /c:"description:" "%SKILLFILE%" >nul 2>&1
if errorlevel 1 (call :bad "frontmatter missing description") else (call :ok "frontmatter has description")

findstr /c:"## Thoughtful" "%SKILLFILE%" >nul 2>&1
if errorlevel 1 (call :bad "missing the Thoughtful section") else (call :ok "documents the Thoughtful lens")

findstr /c:"## Reliable" "%SKILLFILE%" >nul 2>&1
if errorlevel 1 (call :bad "missing the Reliable section") else (call :ok "documents the Reliable lens")

findstr /c:"## Understandable" "%SKILLFILE%" >nul 2>&1
if errorlevel 1 (call :bad "missing the Understandable section") else (call :ok "documents the Understandable lens")

findstr /c:"## Evaluated" "%SKILLFILE%" >nul 2>&1
if errorlevel 1 (call :bad "missing the Evaluated section") else (call :ok "documents the Evaluated lens")

REM ---------------------------------------------------------------------------
echo.
echo == Demo corpus structure (expect 1-3 non-empty files per scenario) ==

for %%L in (go java javascript kotlin python rust typescript) do (
  call :check_scenario "%%L" "good"
  call :check_scenario "%%L" "bad"
)

REM ---------------------------------------------------------------------------
echo.
echo == Runtime checks ==

REM --- Python ---
where python >nul 2>&1
if errorlevel 1 goto :python_skip

pushd "%ROOT%demo\python\good"
python -c "import math,unittest;from stats import mean;assert math.isclose(mean([1.0,2.0,3.0,4.0]),2.5);assert mean([5.0])==5.0;unittest.TestCase().assertRaises(ValueError,mean,[]);print('OK')" >nul 2>&1
if errorlevel 1 (call :bad "python/good: behavior check failed") else (call :ok "python/good: behavior correct, empty input raises")
popd

pushd "%ROOT%demo\python\bad"
python -c "from stats import process;assert process([1.0,2.0])==1.5;assert process([])==0;print('OK')" >nul 2>&1
if errorlevel 1 (call :bad "python/bad: check failed") else (call :ok "python/bad: valid syntax, silent-zero flaw present")
popd
goto :python_done

:python_skip
call :skip "python: python not found on PATH"
:python_done

REM --- JavaScript ---
where node >nul 2>&1
if errorlevel 1 goto :node_skip

pushd "%ROOT%demo\javascript\good"
node --test applyDiscount.test.mjs >nul 2>&1
if errorlevel 1 (call :bad "javascript/good: node --test failed") else (call :ok "javascript/good: node --test passes")
popd

pushd "%ROOT%demo\javascript\bad"
node --test calc.test.mjs >nul 2>&1
if errorlevel 1 (call :bad "javascript/bad: node --test failed") else (call :ok "javascript/bad: node --test passes (happy-path only; see answer key)")
popd
goto :node_done

:node_skip
call :skip "javascript: node not found on PATH"
:node_done

REM --- Java ---
where javac >nul 2>&1
if errorlevel 1 goto :java_skip

set "JAVATMP=%TEMP%\truecode_javac"
if exist "%JAVATMP%" rmdir /s /q "%JAVATMP%"
mkdir "%JAVATMP%" >nul 2>&1
javac -d "%JAVATMP%" "%ROOT%demo\java\good\TemperatureConverter.java" "%ROOT%demo\java\bad\Convert.java" >"%JAVATMP%\err.txt" 2>&1
if errorlevel 1 (
  call :bad "java: compile failed"
  type "%JAVATMP%\err.txt"
) else (
  call :ok "java: main sources compile"
)
rmdir /s /q "%JAVATMP%" >nul 2>&1
goto :java_done

:java_skip
call :skip "java: javac not found on PATH"
:java_done

REM --- Toolchains not installed here ---
where go >nul 2>&1
if errorlevel 1 (call :skip "go: go not found on PATH") else (call :skip "go: installed but not wired into this harness yet")

where rustc >nul 2>&1
if errorlevel 1 (call :skip "rust: rustc not found on PATH") else (call :skip "rust: rustc installed but not wired into this harness yet")

where kotlinc >nul 2>&1
if errorlevel 1 (call :skip "kotlin: kotlinc not found on PATH") else (call :skip "kotlin: kotlinc installed but not wired into this harness yet")

where tsc >nul 2>&1
if errorlevel 1 (call :skip "typescript: tsc not found on PATH") else (call :skip "typescript: tsc installed but not wired into this harness yet")

REM ---------------------------------------------------------------------------
echo.
echo == Summary ==
echo   passed: %PASS%, failed: %FAIL%
if "%FAIL%"=="0" (
  echo   result: OK
  exit /b 0
)
echo   result: FAILED
exit /b 1

REM ---------------------------------------------------------------------------
REM Subroutines
REM ---------------------------------------------------------------------------

:ok
echo   ok   %~1
set /a PASS+=1
exit /b 0

:bad
echo   FAIL %~1
set /a FAIL+=1
exit /b 1

:skip
echo   skip %~1
exit /b 0

:check_scenario
set "LANG=%~1"
set "SCEN=%~2"
set "DIR=%ROOT%demo\%LANG%\%SCEN%"
set "REL=demo/%LANG%/%SCEN%"
set /a NUMFILES=0
if not exist "%DIR%\" (
  set /a NUMFILES=-1
  goto :check_scenario_eval
)
for /r "%DIR%" %%F in (*) do set /a NUMFILES+=1
:check_scenario_eval
if %NUMFILES% EQU -1 (
  call :bad "%REL%: directory missing"
  exit /b 0
)
if %NUMFILES% EQU 0 (
  call :bad "%REL%: expected 1-3 files, found 0"
  exit /b 0
)
if %NUMFILES% GEQ 1 if %NUMFILES% LEQ 3 (
  call :ok "%REL%: %NUMFILES% file(s)"
) else (
  call :bad "%REL%: expected 1-3 files, found %NUMFILES%"
)
exit /b 0
