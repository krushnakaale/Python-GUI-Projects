<div align="center">

# Bank Studio — Mini Banking System

### Python Basic Projects · Project 29

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org/)
[![Kivy](https://img.shields.io/badge/Kivy-GUI-2E8B57?style=for-the-badge)](https://kivy.org/)

**Developed by Krushna Kale**

</div>

---

## Real Output Screenshots

| Default screen | Accounts & transactions screen |
| --- | --- |
| <img src="screenshots/default-screen.png" alt="Default GUI screen" width="340"> | <img src="screenshots/accounts-screen.png" alt="Accounts and transactions GUI screen" width="340"> |

*Captured directly from the running Kivy desktop application.*

Project 29 | Python Basic Projects

Educational offline banking simulator (**Bank Studio**) built with Python, Kivy and SQLite (`bank.sqlite`). Supports creating virtual accounts, depositing, withdrawing, transferring funds between accounts, viewing live balances in `INR` and inspecting per-account transaction history. All monetary amounts are validated with `Decimal` (`0.01` precision up to `100,000,000`) and stored as integer paise, with atomic SQLite transactions rolling back failed transfers. Banking logic is independent of the interface and covered by automated unit tests.

## Features

- Create local virtual accounts (`1–100` character names) with sequential zero-padded IDs (`000001`, `000002`, ...).
- `Deposit`, `Withdraw` and `Transfer` operations backed by atomic SQLite transactions (`CHECK(balance >= 0)`).
- Strict `Decimal` validation rejecting negative, zero, non-finite or more-than-two-decimal amounts (`cents`).
- Live `ACCOUNTS` list and per-account `TRANSACTIONS` ledger ordered newest-first with UTC timestamps.

## Limitations

- Educational simulator using virtual money only; no real banking integration, network access, PIN or user authentication.
- Local SQLite database (`bank.sqlite`) is unencrypted and accessible to the device user; use fictional names only.
- Compiled Windows and Android binaries are not included.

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

With the virtual environment active, run `scripts\build_windows.bat`. Output: `builds/windows/BankStudio.exe`.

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
