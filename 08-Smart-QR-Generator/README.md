<div align="center">

# Smart QR Generator

### Python GUI Projects · Project 08

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python)](https://python.org/)
[![Kivy](https://img.shields.io/badge/Kivy-GUI-2E8B57?style=for-the-badge)](https://kivy.org/)

**Developed by Krushna Kale**

</div>

---

## Source-Based UI Preview

| Default screen | Action screen |
| --- | --- |
| <img src="source-preview.svg" alt="Default UI preview" width="340"> | <img src="action-preview.svg" alt="Action UI preview" width="340"> |

*Illustrative reconstruction from the Python UI source, not a runtime screenshot. Sample values and layout are approximate.*

Offline QR generator with a clean Kivy interface. Supports text, URLs, email, phone and Wi-Fi, dark custom colors, image sizes and error correction. Generate then preview and export PNG. Wi-Fi QR codes contain credentials; share only with intended recipients. No history is stored.

## Windows (Python 3.11 or 3.12)
```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```
Activate the environment before running `scripts\build_windows.bat`. Output: `builds/windows/SmartQRGenerator.exe`. PNG exports: `~/SmartQRExports`.

## Android (Kali WSL2)
Copy the source into Linux home, excluding Windows virtual environments and build outputs. Install compatible Java (JDK 17 recommended), Python, compiler and Android build dependencies per https://buildozer.readthedocs.io/en/latest/installation.html . Create a Linux venv, install buildozer, setuptools and cython<3, then run `bash scripts/build_android.sh`. Output: `builds/android/`. Android PNG exports are app-private, not automatically visible in Gallery. Build compatibility depends on installed toolchain. Debug APK is not a store release.

## Tests
`python -m unittest discover -s tests -v`

## About the Developer

**Krushna Kale — Aspiring Developer | AI & Technology Enthusiast**

I developed this application to explore Python, graphical interfaces, reusable logic and automated testing.

<div align="center">

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github)](https://github.com/krushnakaale)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin)](https://linkedin.com/in/krushnakaale)
[![Instagram](https://img.shields.io/badge/Instagram-E4405F?style=for-the-badge&logo=instagram)](https://instagram.com/krushnakaale/)
[![Portfolio](https://img.shields.io/badge/Portfolio-222222?style=for-the-badge&logo=vercel)](https://krushnakaale.vercel.app/)

**Learn · Build · Improve**

</div>
