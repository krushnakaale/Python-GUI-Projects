@echo off
cd /d "%~dp0.."
python -m pip install -r requirements.txt pyinstaller || exit /b 1
python -m PyInstaller --noconfirm --onefile --windowed --name SmartUnitConverter main.py || exit /b 1
if not exist builds\windows mkdir builds\windows
copy /Y dist\SmartUnitConverter.exe builds\windows\SmartUnitConverter.exe
