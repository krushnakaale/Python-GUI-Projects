<div align="center">

# Voice Studio (Smart Text-to-Speech)

### Python Basic Projects · Project 18

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org/)
[![Kivy](https://img.shields.io/badge/Kivy-GUI-2E8B57?style=for-the-badge)](https://kivy.org/)

**Developed by Krushna Kale**

</div>

---

## Actual Output Screenshots

| Logic execution output | Unit test output |
| --- | --- |
| <img src="screenshots/actual-output.png" alt="Actual logic execution output" width="340"> | <img src="screenshots/test-output.png" alt="Unit test execution output" width="340"> |

*These images render real Python console output (logic execution and `unittest` run), not GUI screenshots or audio playback verification.*

Project 18 | Python Basic Projects

Cross-platform Python/Kivy speech utility (**Voice Studio**) with a dark violet interface, text editor, live word and character counter, system voice selection, speech speed control (`80–300` WPM), Android pitch control (`0.5–2.0`), clipboard copy, clear and stop actions. Windows uses `pyttsx3`; Android uses native `TextToSpeech` via `pyjnius`. Validation and text-counting logic are independent of the interface and covered by automated unit tests.

## Features

- Text editor with live word and character count (`counts`) and Unicode text support.
- System voice selector (`System default` plus available local/offline system voices).
- Adjustable speech speed (`80–300` WPM, default `160`) and Android pitch slider (`0.5–2.0`, default `1.0`).
- One-click `Speak`, `Stop`, `Copy` (to clipboard) and `Clear` controls with live status updates.
- Input validation (`prepare`) enforcing `1–10000` non-whitespace characters and valid speed/pitch ranges.

## Limitations

- Offline speech requires installed offline system voices; there is no audio file export or background speech guarantee.
- Windows pitch adjustment is not supported by `pyttsx3` (pitch applies on Android only).
- Android voice discovery may depend on OS package visibility and installed TTS engines.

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

Logic tests (`7` unit tests in `tests/test_speech.py`) and syntax checked. GUI runtime, audio playback and binary builds have not been verified here.

## Windows executable

With the virtual environment active, run `scripts\build_windows.bat`. Output: `builds/windows/VoiceStudio.exe`.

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
