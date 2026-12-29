@echo off
setlocal

rem Project directory is derived from this script's location, so the script
rem can be run from any working directory.
set "PROJECT_DIR=%~dp0"
set "PROJECT_DIR=%PROJECT_DIR:~0,-1%"

rem Override this by setting IDF_PATH in the environment if needed.
if not defined IDF_PATH (
    set "IDF_PATH=C:\esp\v6.1.1\esp-idf"
)

if not exist "%IDF_PATH%\export.bat" (
    echo ERROR: ESP-IDF was not found at "%IDF_PATH%".
    echo Set the IDF_PATH environment variable to the ESP-IDF directory.
    exit /b 1
)

rem The ESP-IDF installation used by VS Code is stored below C:\Espressif.
if not defined IDF_TOOLS_PATH (
    set "IDF_TOOLS_PATH=C:\Espressif\tools"
)
if not defined IDF_PYTHON_ENV_PATH (
    set "IDF_PYTHON_ENV_PATH=%IDF_TOOLS_PATH%\python\v6.1.1\venv"
)

pushd "%PROJECT_DIR%" || exit /b 1
set "IDF_TARGET=esp32s3"
set "IDF_VERSION=6.1.1"
set "ESP_IDF_VERSION=6.1.1"
set "PYTHONUTF8=1"
set "PATH=%IDF_PYTHON_ENV_PATH%\Scripts;%IDF_TOOLS_PATH%\cmake\4.0.3\bin;%IDF_TOOLS_PATH%\ninja\1.12.1;%IDF_TOOLS_PATH%\xtensa-esp-elf\esp-15.2.0_20251204\xtensa-esp-elf\bin;%PATH%"

"%IDF_PYTHON_ENV_PATH%\Scripts\python.exe" "%IDF_PATH%\tools\idf.py" build
set "BUILD_EXIT_CODE=%ERRORLEVEL%"

popd
exit /b %BUILD_EXIT_CODE%
