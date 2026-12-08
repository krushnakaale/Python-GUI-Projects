@echo off
cd /d "%~dp0.."
python -m pip install pyinstaller || exit /b 1
python -m PyInstaller --noconfirm --onefile --windowed --collect-submodules pyttsx3 --name VoiceStudio --distpath builds/windows main.py
