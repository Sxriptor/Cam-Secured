@echo off
setlocal enabledelayedexpansion
echo Building Discord SD Card Uploader executable...
echo.

REM Check if PyInstaller is installed
python -c "import PyInstaller" 2>nul
if errorlevel 1 (
    echo PyInstaller not found. Installing...
    pip install pyinstaller
    if errorlevel 1 (
        echo Failed to install PyInstaller. Please install it manually:
        echo pip install pyinstaller
        pause
        exit /b 1
    )
)

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo Failed to install dependencies.
    pause
    exit /b 1
)

REM Extract folder icon if it doesn't exist
if not exist "folder_icon.ico" (
    echo Extracting folder icon...
    python extract_folder_icon.py
    if errorlevel 1 (
        echo Warning: Could not extract folder icon. Building without icon...
        set ICON_ARG=--icon=NONE
    ) else (
        set ICON_ARG=--icon=folder_icon.ico
    )
) else (
    echo Using existing folder icon...
    set ICON_ARG=--icon=folder_icon.ico
)

REM Build the executable
echo.
echo Building executable...
pyinstaller --onefile --noconsole --name "SDCardUploader" !ICON_ARG! sd_card_uploader.py

if errorlevel 1 (
    echo Build failed!
    pause
    exit /b 1
)

echo.
echo ========================================
echo Build successful!
echo Executable location: dist\SDCardUploader.exe
echo ========================================
echo.
pause

