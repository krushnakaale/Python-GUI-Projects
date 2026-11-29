# Smart Unit Converter

Project 09 | Python Basic Projects

A clean, offline Kivy application for converting units across eight categories. Conversion logic is independent of the interface and covered by automated tests.

## Features

- Length, weight, temperature, area, volume, speed, time and digital storage.
- Live results, swap units, copy, reset and locally saved conversion history (latest 20, with five displayed).
- Input validation and absolute-zero checks. KB uses decimal units; KiB uses binary units.

## Actual output

The screenshot below captures the real Python conversion demo and automated tests running in a terminal. It is **not** a GUI screenshot: Kivy could not be installed in the offline authoring environment.

![Actual conversion and test output](screenshots/actual-output.png)

Run the same demo with `python -m scripts.demo`.

## Windows setup

Python 3.11 or 3.12 recommended. From this project folder in PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

To add a real GUI screenshot, run the app, use Win+Shift+S, and save the capture as `screenshots/gui.png`. Then add `![Application screenshot](screenshots/gui.png)` to this README.

## Tests

```powershell
py -m unittest discover -s tests -v
```

## Windows executable

With the virtual environment active, run `scripts\build_windows.bat`. Output: `builds/windows/SmartUnitConverter.exe`.

## Android APK (WSL Kali Linux)

Use a Linux filesystem copy of the project, excluding Windows virtual environments and build outputs. Install compatible Python, JDK 17 and Android build dependencies first; Kali rolling packages may require adjustments. See [Buildozer installation](https://buildozer.readthedocs.io/en/latest/installation.html).

```bash
python3 -m venv .venv-linux
source .venv-linux/bin/activate
pip install buildozer setuptools 'cython<3'
bash scripts/build_android.sh
```

Output: `builds/android/`. Copy APK back to Windows if needed. Build configuration is supplied but neither executable nor APK has been compiled or tested here. GUI runtime is also unverified.

## About the Developer

**Krushna Kale | Aspiring Software Developer**

I build practical Python projects to strengthen my programming skills, explore software engineering practices, and turn ideas into functional applications. My focus is clean, maintainable code and continuous learning.

[GitHub](https://github.com/krushnakaale) · [LinkedIn](https://www.linkedin.com/in/krushnakaale/) · [Instagram](https://www.instagram.com/krushnakaale/)
