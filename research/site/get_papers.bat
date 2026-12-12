@echo off
rem Downloads the paper PDFs listed in papers\papers.tsv into papers\. Skips files you already have.
cd /d "%~dp0papers"
for /f "usebackq tokens=1,2 delims=	" %%a in ("papers.tsv") do (
  if not exist "%%a.pdf" (
    echo Downloading %%a
    curl.exe -sSL --fail -A "Mozilla/5.0" --max-time 120 -o "%%a.pdf" "%%b" || (del "%%a.pdf" 2>nul & echo   could not get %%a)
    timeout /t 2 /nobreak >nul
  )
)
echo Done. PDFs are in %cd%
pause
