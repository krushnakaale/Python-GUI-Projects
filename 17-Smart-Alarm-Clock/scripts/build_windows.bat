@echo off
cd /d "%~dp0.."
python -m pip install -r requirements.txt pyinstaller || exit /b 1
python -m PyInstaller --noconfirm --onefile --windowed --name SmartAlarmClock --add-data "alarm.wav;." --distpath builds/windows main.py
