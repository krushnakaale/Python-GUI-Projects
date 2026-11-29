<div align="center">

# To Do List

### Python Basic Projects · Project 05

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Kivy](https://img.shields.io/badge/Kivy-GUI-2E8B57?style=for-the-badge)](https://kivy.org/)
[![Source](https://img.shields.io/badge/Source_Code-GitHub-181717?style=for-the-badge&logo=github)](https://github.com/krushnakaale/Python-Basic-Projects/tree/main/05-To-Do-List)

**Developed by Krushna Kale**

</div>

---

## Source-Based UI Preview

![Reconstructed application interface](source-preview.svg)

*Illustrative reconstruction from the Python UI source, not a runtime screenshot. Sample values and layout are approximate. Existing captured outputs below are retained where available.*


Project 05 of Python Basic Projects. A local-first Kivy task manager with priorities, due dates, search, filters and completion statistics. Tasks are stored in JSON in the application's user data directory.

## Actual Output — GUI Screenshots

The screenshots were captured from the running Kivy interface on Windows.

| Tasks Overview & Progress | New Task Editor |
| ------------------------- | --------------- |
| ![Tasks list with priorities and progress](screenshots/todo-home.png) | ![New task editor modal dialog](screenshots/todo-editor.png) |

## Windows (Python 3.11 or 3.12 recommended)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
python -m unittest discover -s tests
.\scripts\build_windows.bat
```

EXE output: `builds/windows/SmartTodo.exe`.

## Android (Kali WSL2)

Copy the source to the Linux home filesystem, excluding Windows virtual environments. Install compatible Java 17, Android build dependencies and Buildozer as described in https://buildozer.readthedocs.io/en/latest/installation.html . Kali rolling may require a separate compatible Python environment and JDK. Then run:

```bash
python3 -m venv .venv-linux
source .venv-linux/bin/activate
pip install buildozer setuptools 'cython<3'
bash scripts/build_android.sh
```

APK output: `builds/android/`. Copy back to Windows if building in WSL. Debug APK only; no compiled binaries supplied. GUI and packaging require target-platform verification.

## About the Developer

**Krushna Kale — Software Developer & Technology Enthusiast**

I developed this to do list application to practice Python programming, graphical interface development, reusable application logic and software testing through hands-on development.

<div align="center">

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/krushnakaale)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/krushnakaale/)
[![Instagram](https://img.shields.io/badge/Instagram-E4405F?style=for-the-badge&logo=instagram&logoColor=white)](https://www.instagram.com/krushnakaale/)
[![Portfolio](https://img.shields.io/badge/Portfolio-222222?style=for-the-badge&logo=vercel&logoColor=white)](https://krushnakaale.vercel.app/)

**Learn · Build · Improve**

</div>
