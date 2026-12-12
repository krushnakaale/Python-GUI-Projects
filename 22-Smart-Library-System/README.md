<div align="center">

# Library Studio — Smart Library Management System

### Python Basic Projects · Project 22

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org/)
[![Kivy](https://img.shields.io/badge/Kivy-GUI-2E8B57?style=for-the-badge)](https://kivy.org/)

**Developed by Krushna Kale**

</div>

---

## Real Output Screenshots

| Default books screen | Active loans screen |
| --- | --- |
| <img src="screenshots/default-screen.png" alt="Default books GUI screen" width="340"> | <img src="screenshots/loans-screen.png" alt="Active loans GUI screen" width="340"> |

*Captured directly from the running Kivy desktop application.*

Project 22 | Python Basic Projects

Offline educational Python/Kivy and SQLite library management application (**Library Studio**) for managing books, members and loans. Supports searching, adding, updating and deleting unused books, registering members, issuing 14-day loans, returning books and viewing live dashboard totals and loan history. Books with loan history cannot be deleted due to foreign-key constraints, preserving transaction records. Database and loan logic are independent of the interface and covered by automated unit tests.

## Features

- Live dashboard summary (`Titles`, `Available`, `Issued`, `Overdue`) across `Books`, `Members` and `Loans` tabs.
- Add, search (popup results by title or author), update (`Book ID`) and delete unused books (`library.db` SQLite storage).
- Register library members and view member directory by ID.
- Issue books for `14` days (with availability checks inside an immediate SQLite transaction) and return active loans by loan ID.
- View full loan history ordered newest-first with due date and `Active` or return date status.

## Limitations

- The local SQLite database (`library.db`) is not encrypted and there is no multi-user authentication.
- Books with existing loan records cannot be deleted to preserve referential integrity.
- Use sample member names for local testing.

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

With the virtual environment active, run `scripts\build_windows.bat`. Output: `builds/windows/LibraryStudio.exe`.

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
