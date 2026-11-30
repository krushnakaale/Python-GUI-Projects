<div align="center">

# Smart Student Grade Calculator

### Python Basic Projects · Project 10

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org/)
[![Kivy](https://img.shields.io/badge/Kivy-GUI-2E8B57?style=for-the-badge)](https://kivy.org/)

**Developed by Krushna Kale**

</div>

---

## Real Output Screenshots

| Default screen | Result screen |
| --- | --- |
| <img src="screenshots/default-screen.png" alt="Default GUI screen" width="340"> | <img src="screenshots/result-screen.png" alt="Calculated result GUI screen" width="340"> |

*Captured directly from the running Kivy desktop application.*

Project 10 | Python Basic Projects

An offline Python/Kivy academic dashboard with editable subjects, automatic result calculation on demand, input validation, and CSV export. Grade calculation logic is independent of the interface and covered by automated unit tests.

## Features

- Add or remove subjects dynamically and enter marks out of 100.
- Calculates total marks, percentage, overall grade (`A+` to `F`), and pass/fail status with per-subject breakdown.
- Input validation for subject names and mark ranges (`0`–`100`).
- Export student results to a timestamped CSV file (with spreadsheet formula-injection protection) and reset the form cleanly.

## Grading Policy

Each subject is out of 100; passing requires at least 35 in every subject. Grades: `A+` >= 90, `A` >= 80, `B` >= 70, `C` >= 60, `D` >= 50, `E` >= 35; `F` if any subject fails. This is an illustrative policy, not an official board standard.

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

With the virtual environment active, run `scripts\build_windows.bat`. Output: `builds/windows/SmartGradeCalculator.exe`.

## Android APK (WSL Kali Linux)

Use a Linux filesystem copy of the project, excluding Windows virtual environments and build outputs. Install compatible Python, JDK 17 and Android build dependencies first; Kali rolling packages may require adjustments. See [Buildozer installation](https://buildozer.readthedocs.io/en/latest/installation.html).

```bash
python3 -m venv .venv-linux
source .venv-linux/bin/activate
pip install buildozer setuptools 'cython<3'
bash scripts/build_android.sh
```

Output: `builds/android/`. Copy APK back to Windows if needed. CSV files are saved in app-private storage; Android gallery/downloads integration is not included.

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
