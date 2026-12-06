<div align="center">

# Smart Typing Speed Tester

### Python Basic Projects · Project 15

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org/)
[![Kivy](https://img.shields.io/badge/Kivy-GUI-2E8B57?style=for-the-badge)](https://kivy.org/)

**Developed by Krushna Kale**

</div>

---

## Real Output Screenshots

| Default screen | Active typing test |
| --- | --- |
| <img src="screenshots/default-screen.png" alt="Default GUI screen" width="340"> | <img src="screenshots/active-screen.png" alt="Active typing test GUI screen" width="340"> |

*Captured directly from the running Kivy desktop application.*

Project 15 | Python Basic Projects

An offline Python/Kivy typing practice app with a charcoal and amber interface, timed tests (`15` / `30` / `60` seconds), three difficulty levels (`Easy`, `Medium`, `Hard`), live WPM, accuracy, character counts and local history. Typing metrics and history storage logic are independent of the interface and covered by automated unit tests.

## Features

- Timed typing tests (`15`, `30` or `60` seconds) with `Easy`, `Medium` and `Hard` passages.
- Live countdown timer, progress bar, WPM, accuracy percentage and correct/incorrect character counts.
- Local session history (`history.json`, stores last 100 completed tests) with personal best WPM tracking.
- One-click `Restart` and `View recent history` popup.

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

With the virtual environment active, run `scripts\build_windows.bat`. Output: `builds/windows/SmartTypingTester.exe`.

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
