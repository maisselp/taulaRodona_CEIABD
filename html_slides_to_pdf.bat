@echo off
setlocal
set "PY_EXE=C:\Users\mj.lozanoperez\.venvs\taula-rodona\Scripts\python.exe"
set "SCRIPT=%~dp0html_slides_to_pdf.py"

if "%~1"=="" (
  echo Arrossega un fitxer .html damunt d'este .bat o indica la ruta:
  set /p "INPUT_HTML=Fitxer HTML (Enter per a index.html): "
  if "%INPUT_HTML%"=="" set "INPUT_HTML=%~dp0index.html"
) else (
  set "INPUT_HTML=%~1"
)

"%PY_EXE%" "%SCRIPT%" "%INPUT_HTML%"
pause
