@echo off
cd /d "%~dp0.."
python -m pip install pyinstaller -r requirements.txt || exit /b 1
python -m PyInstaller --noconfirm --onefile --windowed --name LibraryStudio --distpath builds/windows main.py
