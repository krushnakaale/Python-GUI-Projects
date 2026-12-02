<div align="center">

# Smart Notepad

### Python Basic Projects · Project 12

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org/)
[![Kivy](https://img.shields.io/badge/Kivy-GUI-2E8B57?style=for-the-badge)](https://kivy.org/)

**Developed by Krushna Kale**

</div>

---

## Real Output Screenshots

| Default screen (Light) | Editor screen (Dark) |
| --- | --- |
| <img src="screenshots/default-screen.png" alt="Default light theme GUI screen" width="340"> | <img src="screenshots/dark-editor-screen.png" alt="Dark theme editor GUI screen" width="340"> |

*Captured directly from the running Kivy desktop application.*

Project 12 | Python Basic Projects

A local-first Python/Kivy note editor with a navy toolbar, light/dark theme, adjustable font size, note search, rename, delete, UTF-8 text storage and autosave every two seconds while running. Notes are plain text in the application data directory, not encrypted. Open and save operate on managed notes, not arbitrary external files. Note management and statistics logic are independent of the interface and covered by automated unit tests.

## Features

- Create, open, save, rename and delete UTF-8 notes in local app storage.
- Live note search, dropdown note selector and autosave every 2 seconds while running.
- Live word, character and line count in the status bar.
- Light/dark theme toggle (persisted in `settings.json`) and adjustable editor font size (`A-` / `A+`).

## Windows setup

Python 3.11 or 3.12+ recommended. From this project folder in PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

## Tests

```powershell
py -m unittest discover -s tests -v
```

## Windows executable

With the virtual environment active, run `scripts\build_windows.bat`. Output: `builds/windows/SmartNotepad.exe`.

## Android APK (WSL Kali Linux)

Use a Linux filesystem copy of the project, excluding Windows virtual environments and build outputs. Install compatible Python, JDK 17 and Android build dependencies first; Kali rolling packages may require adjustments. See [Buildozer installation](https://buildozer.readthedocs.io/en/latest/installation.html).

```bash
python3 -m venv .venv-linux
source .venv-linux/bin/activate
pip install buildozer setuptools 'cython<3'
bash scripts/build_android.sh
```

Output: `builds/android/`. Copy APK back to Windows if needed.

## About the Developer

**Krushna Kale — Software Developer & Technology Enthusiast**

I developed this application to explore Python, graphical interfaces, reusable logic and automated testing.

<div align="center">

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/krushnakaale)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/krushnakaale)
[![Instagram](https://img.shields.io/badge/Instagram-E4405F?style=for-the-badge&logo=instagram&logoColor=white)](https://instagram.com/krushnakaale/)
[![Portfolio](https://img.shields.io/badge/Portfolio-222222?style=for-the-badge&logo=vercel&logoColor=white)](https://krushnakaale.vercel.app/)

**Learn · Build · Improve**

</div>
