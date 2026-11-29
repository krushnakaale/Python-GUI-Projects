<div align="center">

# Rock Paper Scissors

### Python Basic Projects · Project 03

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Kivy](https://img.shields.io/badge/Kivy-GUI-2E8B57?style=for-the-badge)](https://kivy.org/)
[![Source](https://img.shields.io/badge/Source_Code-GitHub-181717?style=for-the-badge&logo=github)](https://github.com/krushnakaale/Python-Basic-Projects/tree/main/03-Rock-Paper-Scissors)

**Developed by Krushna Kale**

</div>

---

## Source-Based UI Preview

![Reconstructed application interface](source-preview.svg)

*Illustrative reconstruction from the Python UI source, not a runtime screenshot. Sample values and layout are approximate. Existing captured outputs below are retained where available.*


A clean, cross-platform Rock Paper Scissors game built with **Python and Kivy**.

## Actual Output

No runtime screenshot is currently tracked for this project. Run the Kivy application using the Windows setup below to view the actual interface. A screenshot must be captured from a real run before adding it here.

## Features

- Professional, minimal light UI
- Play against a computer using randomized choices
- Best-of-3, best-of-5, or best-of-7 matches
- Round-by-round feedback and recent history
- Lifetime match wins/losses saved locally as JSON
- Responsive layout for Windows and Android
- Pure Python game logic with automated tests

## Requirements

- Python 3.10+ recommended
- Kivy (see `requirements.txt`)

## Run on Windows (PowerShell)

```powershell
cd E:\Python-Basic-Projects\Python-Basic-Projects\03-Rock-Paper-Scissors
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python main.py
```

## Run tests

```powershell
python -m unittest discover -s tests -v
```

## Build Windows EXE

From an activated Windows Python environment:

```powershell
.\scripts\build_windows.bat
```

Output: `builds/windows/RockPaperScissors.exe`. The Windows build script uses PyInstaller. Antivirus may inspect newly built executables.

## Build Android APK using Kali Linux on WSL2

Android builds require a Linux environment, Java, Buildozer and Android SDK/NDK dependencies. Kali is less commonly tested than Ubuntu for Buildozer, so adjustments may be required. Keep the project in the **Linux home filesystem**, not under `/mnt/e`, during compilation.

```bash
sudo apt update
sudo apt install -y default-jdk git zip unzip python3 python3-venv python3-pip python3-dev build-essential autoconf automake libtool pkg-config cmake libffi-dev libssl-dev zlib1g-dev
mkdir -p ~/Python-Basic-Projects
cp -r /mnt/e/Python-Basic-Projects/Python-Basic-Projects/03-Rock-Paper-Scissors ~/Python-Basic-Projects/
cd ~/Python-Basic-Projects/03-Rock-Paper-Scissors
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install buildozer 'cython<3'
bash scripts/build_android.sh
```

Buildozer downloads the Android toolchain on first use. Additional Kali-specific dependencies may be necessary. Output is copied to `builds/android/` after a successful build. To copy to Windows:

```bash
mkdir -p /mnt/e/Python-Basic-Projects/Python-Basic-Projects/03-Rock-Paper-Scissors/builds/android
cp builds/android/*.apk /mnt/e/Python-Basic-Projects/Python-Basic-Projects/03-Rock-Paper-Scissors/builds/android/
```

**Note:** Source code and build scripts are included; compiled `.exe` and `.apk` are not prebuilt. Validate builds on your own devices.

## Project structure

```text
03-Rock-Paper-Scissors/
├── main.py
├── game_logic.py
├── requirements.txt
├── buildozer.spec
├── README.md
├── .gitignore
├── tests/test_game_logic.py
├── scripts/build_windows.bat
├── scripts/build_android.sh
└── builds/
    ├── windows/
    └── android/
```

## About the Developer

**Krushna Kale — Software Developer & Technology Enthusiast**

I developed this rock paper scissors application to practice Python programming, graphical interface development, reusable application logic and software testing through hands-on development.

<div align="center">

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/krushnakaale)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/krushnakaale/)
[![Instagram](https://img.shields.io/badge/Instagram-E4405F?style=for-the-badge&logo=instagram&logoColor=white)](https://www.instagram.com/krushnakaale/)
[![Portfolio](https://img.shields.io/badge/Portfolio-222222?style=for-the-badge&logo=vercel&logoColor=white)](https://krushnakaale.vercel.app/)

**Learn · Build · Improve**

</div>
