<div align="center">

# Weather Studio — Smart Weather App

### Python Basic Projects · Project 25

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org/)
[![Kivy](https://img.shields.io/badge/Kivy-GUI-2E8B57?style=for-the-badge)](https://kivy.org/)

**Developed by Krushna Kale**

</div>

---

## Real Output Screenshots

| Default screen | 7-day forecast screen |
| --- | --- |
| <img src="screenshots/default-screen.png" alt="Default GUI screen" width="340"> | <img src="screenshots/forecast-screen.png" alt="7-day forecast GUI screen" width="340"> |

*Captured directly from the running Kivy desktop application (forecast view uses sample cached data).*

Project 25 | Python Basic Projects

A Python/Kivy weather dashboard (**Weather Studio**) featuring city geocoding search, location selection popup, current weather conditions, 7-day forecast, `°C` / `°F` switching and local last-result caching (`weather.json`). Weather and geocoding data are supplied by [Open-Meteo](https://open-meteo.com/). Formatting, temperature conversion, weather-code mapping and cache logic are independent of the interface and covered by automated unit tests.

## Features

- City geocoding search (`geocoding-api.open-meteo.com`) returning up to 5 matching locations in a selection popup.
- Displays current temperature, apparent ("feels like") temperature, weather condition, humidity (`%`) and wind speed (`km/h`).
- Scrollable `7-DAY FORECAST` listing daily weather condition and min/max temperatures.
- Instant `Switch °C / °F` toggle and atomic local caching (`weather.json`) for offline startup fallback.

## Limitations & Notes

- Internet access is required to search cities and refresh weather; no API key is needed for Open-Meteo's public non-commercial endpoint (check provider terms before commercial use).
- Cached weather data may be stale; live network requests and binary builds were not runtime-verified here.
- Educational utility only, not an emergency weather warning service.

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

With the virtual environment active, run `scripts\build_windows.bat`. Output: `builds/windows/WeatherStudio.exe`.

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
