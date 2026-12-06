<div align="center">

# Smart Expense Tracker

### Python Basic Projects · Project 16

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

Project 16 | Python Basic Projects

Offline Python/Kivy personal transaction dashboard with income, expenses, balance, category bars, month filter, edit/delete and CSV export. Data is stored locally in app-private JSON (`ledger.json`), not encrypted, with no bank connection. Ledger, validation and CSV export logic are independent of the interface and covered by automated unit tests.

## Features

- Track `Income` and `Expense` transactions with live `AVAILABLE BALANCE`, total income and total expenses in `INR`.
- Spending breakdown with progress bars across six categories (`Food`, `Travel`, `Shopping`, `Education`, `Bills`, `Other`).
- Filter transactions by month (`YYYY-MM`) and manage entries with add, edit and confirmation-protected delete dialogs.
- Local atomic JSON persistence (`ledger.json`) with decimal amount validation (`> 0` up to 2 decimal places) and ISO date validation (`YYYY-MM-DD`).
- Export filtered or full transaction history to `transactions.csv` in app storage with spreadsheet formula-prefix sanitization.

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

Logic tests (`8` unit tests in `tests/test_expense.py`) and syntax checked. GUI runtime and binary builds have not been verified here.

## Windows executable

With the virtual environment active, run `scripts\build_windows.bat`. Output: `builds/windows/SmartExpenseTracker.exe`.

## Android APK (WSL Kali Linux)

Use a Linux filesystem copy of the project, excluding Windows virtual environments and build outputs. Install compatible Python, JDK 17 and Android build dependencies first; Kali rolling packages may require adjustments. See [Buildozer installation](https://buildozer.readthedocs.io/en/latest/installation.html).

```bash
python3 -m venv .venv-linux
source .venv-linux/bin/activate
pip install buildozer setuptools 'cython<3'
bash scripts/build_android.sh
```

Output: `builds/android/`. CSV exports remain in app storage. Copy APK back to Windows if needed.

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
