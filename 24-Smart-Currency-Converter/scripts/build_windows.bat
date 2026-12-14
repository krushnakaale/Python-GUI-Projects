@echo off
cd /d "%~dp0.."
python -m pip install pyinstaller || exit /b 1
python -m PyInstaller --noconfirm --onefile --windowed --name CurrencyStudio --distpath builds/windows main.py
