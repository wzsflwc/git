@echo off
chcp 65001 >nul
setlocal

title Hydrology Knowledge Base RAG
set "PYTHONUTF8=1"
set "PYTHONIOENCODING=utf-8"
set "PROJECT_DIR=%~dp0hydrology_rag"
set "VENV_PYTHON=%PROJECT_DIR%\.venv\Scripts\python.exe"

echo.
echo ========================================
echo        Hydrology Knowledge Base RAG
echo ========================================
echo.

if not exist "%PROJECT_DIR%\main.py" (
    echo [ERROR] Project not found: %PROJECT_DIR%
    echo Keep this launcher in the workspace root and try again.
    goto :failed
)

cd /d "%PROJECT_DIR%"

if not exist ".env" (
    echo [ERROR] Missing configuration file: %PROJECT_DIR%\.env
    echo Create .env from .env.example and set DEEPSEEK_API_KEY.
    goto :failed
)

if not exist "%VENV_PYTHON%" (
    echo [SETUP] Creating Python virtual environment .venv ...
    where py >nul 2>nul
    if not errorlevel 1 (
        py -3 -m venv .venv
    ) else (
        where python >nul 2>nul
        if errorlevel 1 (
            echo [ERROR] Python was not found. Install Python 3.11 or newer.
            goto :failed
        )
        python -m venv .venv
    )
    if errorlevel 1 goto :failed
)

"%VENV_PYTHON%" -c "import importlib.util as u,sys; names=('numpy','openai','dotenv','sentence_transformers','pypdf','docx','pptx','openpyxl','bs4','streamlit','pymupdf','rapidocr','onnxruntime'); sys.exit(0 if all(u.find_spec(n) for n in names) else 1)" >nul 2>nul
if errorlevel 1 (
    echo [SETUP] Installing project dependencies. Keep the network connected ...
    "%VENV_PYTHON%" -m pip install --upgrade pip
    if errorlevel 1 goto :failed
    "%VENV_PYTHON%" -m pip install -e .
    if errorlevel 1 goto :failed
)

"%VENV_PYTHON%" -c "from rag_core.settings import load_settings; load_settings().require_api_key()" >nul
if errorlevel 1 (
    echo.
    echo [ERROR] Set a valid DEEPSEEK_API_KEY in .env and try again.
    goto :failed
)

echo.
echo [SETUP] Checking and updating the knowledge-base index ...
"%VENV_PYTHON%" main.py build
if errorlevel 1 goto :failed

echo.
echo [READY] Opening the knowledge-base website in your browser.
echo         Keep this window open while using the website.
echo.
"%VENV_PYTHON%" -m streamlit run app.py --server.headless false --browser.gatherUsageStats false
if errorlevel 1 goto :failed
goto :end

:failed
echo.
echo Startup failed. Review the error message above.
pause
exit /b 1

:end
echo.
echo Website closed.
pause
endlocal
