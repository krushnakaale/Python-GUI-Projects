<div align="center">

# Chat Studio — Smart Chatbot

### Python Basic Projects · Project 27

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org/)
[![Kivy](https://img.shields.io/badge/Kivy-GUI-2E8B57?style=for-the-badge)](https://kivy.org/)

**Developed by Krushna Kale**

</div>

---

## Real Output Screenshots

| Default screen | Active chat screen |
| --- | --- |
| <img src="screenshots/default-screen.png" alt="Default GUI screen" width="340"> | <img src="screenshots/chat-screen.png" alt="Active chat conversation GUI screen" width="340"> |

*Captured directly from the running Kivy desktop application.*

Project 27 | Python Basic Projects

Offline rule-based educational chatbot (**Chat Studio**) built with Python and Kivy, featuring quick prompt buttons (`Hello`, `Python`, `Time`), local date/time replies, regex keyword rules, atomic JSON chat history (`history.json`) and a confirmation-protected `Clear chat` dialog. No AI API or internet connection is required. Reply matching and history storage logic are independent of the interface and covered by automated unit tests.

## Features

- Rule-based offline replies (`reply`) supporting greetings, Python basics (`python`, `variables`, `loops`, `functions`), gratitude, farewells, and local `time` / `date` queries.
- One-tap quick prompt buttons (`Hello`, `Python`, `Time`) alongside keyboard Enter or `Send` submission (capped at `2000` characters per message).
- Scrollable message feed with distinct colors for `You` and `Bot`, persisted atomically in app-private `history.json` (retaining the latest `200` messages).
- Confirmation popup (`Confirm`) before clearing saved local chat history.

## Limitations

- Rule-based matcher supporting a small English vocabulary only — not generative AI.
- Local chat history (`history.json`) is unencrypted and capped at 200 messages; avoid entering sensitive data.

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

With the virtual environment active, run `scripts\build_windows.bat`. Output: `builds/windows/ChatStudio.exe`.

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
