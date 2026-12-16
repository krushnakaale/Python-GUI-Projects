<div align="center">

# Email Studio — Smart Email Validator

### Python Basic Projects · Project 26

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org/)
[![Kivy](https://img.shields.io/badge/Kivy-GUI-2E8B57?style=for-the-badge)](https://kivy.org/)

**Developed by Krushna Kale**

</div>

---

## Real Output Screenshots

| Default screen | Validated results screen |
| --- | --- |
| <img src="screenshots/default-screen.png" alt="Default GUI screen" width="340"> | <img src="screenshots/validated-screen.png" alt="Validated email results GUI screen" width="340"> |

*Captured directly from the running Kivy desktop application.*

Project 26 | Python Basic Projects

A local Python/Kivy application (**Email Studio**) for common ASCII email syntax checks, bulk validation, case-insensitive domain duplicate detection, CSV report export and optional single-domain DNS `MX` record lookup (`dnspython`). Validation, duplicate tracking and CSV export logic are independent of the interface and covered by automated unit tests.

## Features

- Bulk syntax checks (`Validate`) on multi-line input (`254`-char limit, local-part length/dot rules, ASCII domain labels and alphabetic TLD).
- Case-insensitive domain duplicate detection (`Unique` vs `Duplicate`) across entered addresses.
- Optional single-address domain `MX` lookup (`Check MX`) using `dnspython` in a background thread (`lifetime=5` seconds).
- `Export CSV` saves `email-report.csv` in the application data directory with spreadsheet formula-prefix sanitization.

## Limitations

- No SMTP probing or mailbox verification; DNS `MX` checks require internet access and do not prove deliverability.
- Internationalized (non-ASCII) and quoted email addresses are outside this basic validator's scope.
- Use only email addresses you have permission to process.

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

With the virtual environment active, run `scripts\build_windows.bat`. Output: `builds/windows/EmailStudio.exe`.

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
