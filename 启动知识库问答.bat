@echo off
rem 使用 UTF-8 代码页和 Python UTF-8 模式，保证中文路径与日志正常显示。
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

rem 第一步：确认启动器仍位于工作区根目录。
if not exist "%PROJECT_DIR%\main.py" (
    echo [ERROR] Project not found: %PROJECT_DIR%
    echo Keep this launcher in the workspace root and try again.
    goto :failed
)

cd /d "%PROJECT_DIR%"

rem 第二步：配置文件必须存在，但其中的密钥不会提交到 Git。
if not exist ".env" (
    echo [ERROR] Missing configuration file: %PROJECT_DIR%\.env
    echo Create .env from .env.example and set DEEPSEEK_API_KEY.
    goto :failed
)

rem 第三步：首次启动时自动创建项目专用虚拟环境。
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

rem 第四步：仅在依赖不完整时联网安装，缩短日常启动时间。
"%VENV_PYTHON%" -c "import importlib.util as u,sys; names=('numpy','openai','dotenv','sentence_transformers','pypdf','docx','pptx','openpyxl','bs4','streamlit','pymupdf','rapidocr','onnxruntime'); sys.exit(0 if all(u.find_spec(n) for n in names) else 1)" >nul 2>nul
if errorlevel 1 (
    echo [SETUP] Installing project dependencies. Keep the network connected ...
    "%VENV_PYTHON%" -m pip install --upgrade pip
    if errorlevel 1 goto :failed
    "%VENV_PYTHON%" -m pip install -e .
    if errorlevel 1 goto :failed
)

rem 第五步：在耗时建库前验证 DeepSeek 密钥是否可用。
"%VENV_PYTHON%" -c "from rag_core.settings import load_settings; load_settings().require_api_key()" >nul
if errorlevel 1 (
    echo.
    echo [ERROR] Set a valid DEEPSEEK_API_KEY in .env and try again.
    goto :failed
)

echo.
echo [SETUP] Checking and updating the knowledge-base index ...
rem 第六步：增量建库会复用内容摘要未变化的文件向量。
"%VENV_PYTHON%" main.py build
if errorlevel 1 goto :failed

echo.
echo [READY] Opening the knowledge-base website in your browser.
echo         Keep this window open while using the website.
echo.
rem 最后以前台方式启动网页；关闭网页服务后脚本会进入 :end。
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
