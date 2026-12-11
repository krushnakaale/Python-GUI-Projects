<div align="center">

# Auth Studio — Smart Login System

### Python Basic Projects · Project 21

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org/)
[![Kivy](https://img.shields.io/badge/Kivy-GUI-2E8B57?style=for-the-badge)](https://kivy.org/)

**Developed by Krushna Kale**

</div>

---

## Real Output Screenshots

| Default login screen | Workspace screen |
| --- | --- |
| <img src="screenshots/default-screen.png" alt="Default login GUI screen" width="340"> | <img src="screenshots/profile-screen.png" alt="Authenticated workspace GUI screen" width="340"> |

*Captured directly from the running Kivy desktop application.*

Project 21 | Python Basic Projects

Local educational login and registration application (**Auth Studio**) built with Python, Kivy and SQLite. Includes salted `PBKDF2-HMAC-SHA256` (`600,000` iterations) password hashing, constant-time digest comparison (`hmac.compare_digest`), parameterized SQL queries, registration, sign-in, password visibility toggle, password change and sign-out. Authentication and validation logic are independent of the interface and covered by automated unit tests.

## Features

- User registration (`Username`, `Email`, `Password`) with regex validation (`3–32` alphanumeric/underscore username, email format up to `254` characters) and `12–256` character password policy.
- Salted `PBKDF2-HMAC-SHA256` (`600,000` iterations, 16-byte random salt) stored in app-private `accounts.sqlite3` using parameterized SQLite queries and case-insensitive uniqueness (`COLLATE NOCASE`).
- Sign-in with constant-time verification (`hmac.compare_digest`) and `Show / hide passwords` toggle across password fields.
- Authenticated workspace displaying username and email with `Change password` and `Sign out` flows.

## Limitations & Security Notes

- Educational demo only, not production authentication: no remote server, email verification, password recovery, MFA or login rate limiting.
- The local SQLite database file is not encrypted (passwords are hashed); email is format-validated only.
- Hashing runs synchronously on the UI thread and may briefly pause the interface during sign-in, registration or password changes.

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

With the virtual environment active, run `scripts\build_windows.bat`. Output: `builds/windows/AuthStudio.exe`.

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
