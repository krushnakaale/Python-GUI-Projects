<div align="center">

# Smart Unit Converter

### Python Basic Projects · Project 09

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python)](https://python.org/)
[![Kivy](https://img.shields.io/badge/Kivy-GUI-2E8B57?style=for-the-badge)](https://kivy.org/)

**Developed by Krushna Kale**

</div>

---

## Source-Based UI Preview

![Reconstructed application interface](source-preview.svg)

*Illustrative reconstruction from the Python UI source, not a runtime screenshot. Sample values and layout are approximate. Existing captured outputs below are retained where available.*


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

**Krushna Kale — Software Developer & Technology Enthusiast**

I developed this application to explore Python, graphical interfaces, reusable logic and automated testing.

<div align="center">

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github)](https://github.com/krushnakaale)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin)](https://linkedin.com/in/krushnakaale)
[![Instagram](https://img.shields.io/badge/Instagram-E4405F?style=for-the-badge&logo=instagram)](https://instagram.com/krushnakaale/)
[![Portfolio](https://img.shields.io/badge/Portfolio-222222?style=for-the-badge&logo=vercel)](https://krushnakaale.vercel.app/)

**Learn · Build · Improve**

</div>
