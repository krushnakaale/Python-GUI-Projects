<div align="center">

# Currency Studio — Smart Currency Converter

### Python Basic Projects · Project 24

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org/)
[![Kivy](https://img.shields.io/badge/Kivy-GUI-2E8B57?style=for-the-badge)](https://kivy.org/)

**Developed by Krushna Kale**

</div>

---

## Real Output Screenshots

| Default screen | Saved conversions screen |
| --- | --- |
| <img src="screenshots/default-screen.png" alt="Default GUI screen" width="340"> | <img src="screenshots/converted-screen.png" alt="Converted currency and history GUI screen" width="340"> |

*Captured directly from the running Kivy desktop application.*

Project 24 | Python Basic Projects

A local-first Python/Kivy currency converter (**Currency Studio**) using `Decimal` arithmetic (`0.01` precision), currency swapping, optional online rate refresh via [ExchangeRate-API](https://www.exchangerate-api.com/) and a 50-entry local conversion history (`history.json`). Built-in sample rates are illustrative, not live market data; refreshed online rates are cached locally (`rates.json`) with their source timestamp. Conversion, validation and cache logic are independent of the interface and covered by automated unit tests.

## Features

- Live `Decimal` currency conversion across 10 currencies (`USD`, `INR`, `EUR`, `GBP`, `JPY`, `AED`, `CAD`, `AUD`, `CHF`, `CNY`) with `0.01` rounding and nonnegative validation (`0` to `1e12`).
- One-click `Swap` between source and target currency spinners with instant recalculation.
- `Convert & save` stores up to 50 recent conversions in app-private `history.json` with the rate source label.
- `Refresh online rates` fetches latest USD-based rates from `open.er-api.com` in a background thread and caches them atomically in `rates.json`.

## Limitations

- Built-in sample rates are illustrative only, not live market data.
- Online refresh uses the open ExchangeRate-API endpoint (`open.er-api.com`) with no API key required; endpoint availability is not guaranteed and was not runtime-verified here.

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

With the virtual environment active, run `scripts\build_windows.bat`. Output: `builds/windows/CurrencyStudio.exe`.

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
