<div align="center">

# Password Generator

### Python Basic Projects · Project 04

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Kivy](https://img.shields.io/badge/Kivy-GUI-2E8B57?style=for-the-badge)](https://kivy.org/)
[![Source](https://img.shields.io/badge/Source_Code-GitHub-181717?style=for-the-badge&logo=github)](https://github.com/krushnakaale/Python-Basic-Projects/tree/main/04-Password-Generator)

**Developed by Krushna Kale**

</div>

---

## Source-Based UI Preview

![Reconstructed application interface](source-preview.svg)

*Illustrative reconstruction from the Python UI source, not a runtime screenshot. Sample values and layout are approximate. Existing captured outputs below are retained where available.*


A clean cross-platform password generator built with Python and Kivy. Uses the standard-library `secrets` module, configurable character groups, length, ambiguous-character filtering, and clipboard copying. The strength label is a simple heuristic, not a security guarantee. No passwords are written to disk by the app; OS clipboard history may retain copied values.

## Actual Output — GUI Screenshots

The screenshots were captured from the running Kivy interface on Windows.

| Default Generator View | Custom Settings & Exclusions |
| ---------------------- | ---------------------------- |
| ![Default view with 16 character strong password and options](screenshots/generator-home.png) | ![Custom 24 character password with similar characters excluded](screenshots/generator-custom.png) |

## Windows setup
Use Python 3.11 or 3.12 with Kivy wheels available.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
```

## Tests
```powershell
python -m unittest discover -s tests -v
```

## Windows EXE
With the environment activated, run `.\scripts\build_windows.bat`. Output: `builds/windows/PasswordGenerator.exe`.

## Android APK (WSL Kali Linux)
Install compatible Java (JDK 17 recommended), Python, compiler, zip/unzip, autoconf, automake, libtool, pkg-config, libffi-dev, libssl-dev, zlib development headers and other Buildozer prerequisites. Use a Linux filesystem, not /mnt/e, for builds. A supported Python version and compatible python-for-android toolchain are required; Kali rolling may need additional adjustments.

```bash
mkdir -p ~/Python-Basic-Projects
cp -r /mnt/e/Python-Basic-Projects/Python-Basic-Projects/04-Password-Generator ~/Python-Basic-Projects/
cd ~/Python-Basic-Projects/04-Password-Generator
python3 -m venv .venv-linux
source .venv-linux/bin/activate
pip install buildozer setuptools 'cython<3'
bash scripts/build_android.sh
cp builds/android/*.apk /mnt/e/Python-Basic-Projects/Python-Basic-Projects/04-Password-Generator/builds/android/
```

See https://buildozer.readthedocs.io/en/latest/installation.html for prerequisites. APK is a debug build for testing. Compiled binaries are not included; use GitHub Releases for distribution.

## About the Developer

**Krushna Kale — Software Developer & Technology Enthusiast**

I developed this password generator application to practice Python programming, graphical interface development, reusable application logic and software testing through hands-on development.

<div align="center">

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/krushnakaale)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/krushnakaale/)
[![Instagram](https://img.shields.io/badge/Instagram-E4405F?style=for-the-badge&logo=instagram&logoColor=white)](https://www.instagram.com/krushnakaale/)
[![Portfolio](https://img.shields.io/badge/Portfolio-222222?style=for-the-badge&logo=vercel&logoColor=white)](https://krushnakaale.vercel.app/)

**Learn · Build · Improve**

</div>
