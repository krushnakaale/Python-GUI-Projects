<div align="center">

# Smart Alarm Clock

### Python Basic Projects · Project 17

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org/)
[![Kivy](https://img.shields.io/badge/Kivy-GUI-2E8B57?style=for-the-badge)](https://kivy.org/)

**Developed by Krushna Kale**

</div>

---

## Actual Output Screenshots

| Logic execution output | Unit test output |
| --- | --- |
| <img src="screenshots/actual-output.png" alt="Actual logic execution output" width="340"> | <img src="screenshots/test-output.png" alt="Unit test execution output" width="340"> |

*These images render real Python console output (logic execution and `unittest` run), not GUI screenshots.*

Project 17 | Python Basic Projects

Offline Python/Kivy alarm clock with a midnight violet interface, live 24-hour digital clock, daily alarms, custom labels, enable/disable toggles, deletion, looping WAV alert sound (`alarm.wav`) and 5-minute snooze. Alarms are saved locally in app-private JSON (`alarms.json`). Alarm scheduling and storage logic are independent of the interface and covered by automated unit tests.

## Features

- Live 24-hour digital clock (`HH:MM:SS`) updated every second while the app is open.
- Add daily alarms in 24-hour `HH:MM` format with optional custom labels (defaults to `Alarm`).
- Toggle alarms `ON`/`OFF` or delete alarms at any time, persisted atomically in `alarms.json`.
- Alarm alert popup with looping `alarm.wav` playback, `Snooze 5 min` and `Dismiss` actions.
- Duplicate-trigger prevention per day (`last`) and snooze timestamp tracking independent of the UI.

## Limitations

- Keep the application running and the device awake; there is no background Android alarm service, OS notification or missed-alarm recovery.
- Sound playback depends on the platform Kivy audio provider.
- Daily alarms use local system time.

## Windows setup

Python 3.11 or 3.12 recommended. From this project folder in PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

## Tests

```powershell
python -m unittest discover -s tests -v
```

Logic tests (`7` unit tests in `tests/test_alarm.py`) and syntax checked. GUI runtime and binary builds have not been verified here.

## Windows executable

With the virtual environment active, run `scripts\build_windows.bat`. Output: `builds/windows/SmartAlarmClock.exe` (bundles `alarm.wav`).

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
