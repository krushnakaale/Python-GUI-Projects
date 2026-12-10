<div align="center">

# Time Studio — Smart Countdown Timer

### Python Basic Projects · Project 20

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org/)
[![Kivy](https://img.shields.io/badge/Kivy-GUI-2E8B57?style=for-the-badge)](https://kivy.org/)

**Developed by Krushna Kale**

</div>

---

## Real Output Screenshots

| Default screen | Running timer screen |
| --- | --- |
| <img src="screenshots/default-screen.png" alt="Default GUI screen" width="340"> | <img src="screenshots/running-screen.png" alt="Running countdown timer GUI screen" width="340"> |

*Captured directly from the running Kivy desktop application.*

Project 20 | Python Basic Projects

A local-first Python/Kivy countdown timer (**Time Studio**) with a cyan-on-navy interface, circular progress ring, custom `Hours` / `Minutes` / `Seconds` input, quick presets (`1`, `5`, `10`, `15`, `25`, `60` minutes), `Set / Start`, `Pause / Resume`, `Reset`, completion sound (`alarm.wav`) and local completion history (`history.json`). The `25 min` preset is suitable for study sessions; breaks are manually started. Timer state and formatting logic are independent of the interface and covered by automated unit tests.

## Features

- Circular progress ring (`Ring`) with live `HH:MM:SS` countdown display updated at `0.1s` intervals using a monotonic clock (`time.monotonic`).
- Custom duration (`0–99` hours, `0–59` minutes, `0–59` seconds) plus six one-click presets (`1`, `5`, `10`, `15`, `25`, `60` min).
- `Set / Start`, `Pause / Resume` and `Reset` controls, stopping active alert audio on reset.
- Plays `alarm.wav` on completion and stores the last 100 completed sessions in app-private `history.json` (showing the 2 most recent entries).

## Limitations

- Keep the app open and the device awake for reliable completion alerts; there is no background service.
- Active countdown sessions are not persisted across app exit.
- Audio playback and binary builds depend on the target platform's audio provider and build environment.

## Windows setup

Python 3.11 or 3.12 recommended. From this project folder in PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

## Tests

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

## Windows executable

With the virtual environment active, run `scripts\build_windows.bat`. Output: `builds/windows/TimeStudio.exe` (bundles `alarm.wav`).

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
