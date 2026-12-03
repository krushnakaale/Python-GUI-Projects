<div align="center">

# Smart Dice Simulator

### Python Basic Projects · Project 13

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org/)
[![Kivy](https://img.shields.io/badge/Kivy-GUI-2E8B57?style=for-the-badge)](https://kivy.org/)

**Developed by Krushna Kale**

</div>

---

## Real Output Screenshots

| Default screen | Rolled dice screen |
| --- | --- |
| <img src="screenshots/default-screen.png" alt="Default GUI screen" width="340"> | <img src="screenshots/rolled-screen.png" alt="Rolled dice GUI screen" width="340"> |

*Captured directly from the running Kivy desktop application.*

Project 13 | Python Basic Projects

Offline educational dice and probability simulator with a dark navy Kivy interface, graphical D6 pips, numbered polyhedral dice (`D4`, `D6`, `D8`, `D12`, `D20`), 1–6 dice per roll, session statistics and recent roll history. No external APIs. History resets on exit. Dice session logic is independent of the interface and covered by automated unit tests.

## Features

- Roll 1 to 6 dice at once with selectable die types (`D4`, `D6`, `D8`, `D12`, `D20`).
- Graphical pip rendering for `D6` dice and clear numeric faces for polyhedral dice.
- Live session statistics (`Rolls`, `Avg`, `Best`), roll total and recent roll history (last 8 rolls).
- One-click `Reset session` to clear totals, stats and history.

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

With the virtual environment active, run `scripts\build_windows.bat`. Output: `builds/windows/SmartDiceSimulator.exe`.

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
