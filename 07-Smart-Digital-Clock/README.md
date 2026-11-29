<div align="center">

# Smart Digital Clock

### Python Basic Projects · Project 07

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Kivy](https://img.shields.io/badge/Kivy-GUI-2E8B57?style=for-the-badge)](https://kivy.org/)
[![Source](https://img.shields.io/badge/Source_Code-GitHub-181717?style=for-the-badge&logo=github)](https://github.com/krushnakaale/Python-Basic-Projects/tree/main/07-Smart-Digital-Clock)

**Developed by Krushna Kale**

</div>

---

## Source-Based UI Preview

![Reconstructed application interface](source-preview.svg)

*Illustrative reconstruction from the Python UI source, not a runtime screenshot. Sample values and layout are approximate. Existing captured outputs below are retained where available.*


A minimal cross-platform clock with world time, stopwatch, laps, countdown and persistent theme settings. Timer feedback is visual; background alarms are not supported.

## Actual Output — GUI Screenshots

### Clock

![Clock showing India time and the date in dark mode](screenshots/clock.png)

### World clock

![World clock showing India, London, New York, Tokyo, and Dubai in light mode](screenshots/world-clock.png)

### Stopwatch

![Stopwatch showing elapsed time and a recorded lap](screenshots/stopwatch.png)

### Countdown timer

![A 30-second countdown in progress](screenshots/timer.png)

## Windows

Use Python 3.11 or 3.12.

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
.\scripts\build_windows.bat
```

EXE output: `builds/windows/SmartDigitalClock.exe`.

## Android (Kali WSL2)

Copy source to the Linux home filesystem, excluding Windows virtual environments and build caches. Install compatible Java, compiler and Android build dependencies first.

```bash
python3 -m venv .venv-linux
source .venv-linux/bin/activate
pip install buildozer setuptools 'cython<3'
bash scripts/build_android.sh
```

APK output: `builds/android/`. Android toolchain compatibility depends on the installed versions.

## Tests

`python -m unittest discover -s tests`

## About the Developer

**Krushna Kale — Software Developer & Technology Enthusiast**

I developed this smart digital clock application to practice Python programming, graphical interface development, reusable application logic and software testing through hands-on development.

<div align="center">

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/krushnakaale)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/krushnakaale/)
[![Instagram](https://img.shields.io/badge/Instagram-E4405F?style=for-the-badge&logo=instagram&logoColor=white)](https://www.instagram.com/krushnakaale/)
[![Portfolio](https://img.shields.io/badge/Portfolio-222222?style=for-the-badge&logo=vercel&logoColor=white)](https://krushnakaale.vercel.app/)

**Learn · Build · Improve**

</div>
