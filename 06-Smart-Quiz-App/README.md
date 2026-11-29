<div align="center">

# Smart Quiz App

### Python GUI Projects · Project 06

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Kivy](https://img.shields.io/badge/Kivy-GUI-2E8B57?style=for-the-badge)](https://kivy.org/)
[![Source](https://img.shields.io/badge/Source_Code-GitHub-181717?style=for-the-badge&logo=github)](https://github.com/krushnakaale/Python-GUI-Projects/tree/main/06-Smart-Quiz-App)

**Developed by Krushna Kale**

</div>

---

## Source-Based UI Preview

| Default screen | Action screen |
| --- | --- |
| <img src="source-preview.svg" alt="Default UI preview" width="340"> | <img src="action-preview.svg" alt="Action UI preview" width="340"> |

*Illustrative reconstruction from the Python UI source, not a runtime screenshot. Sample values and layout are approximate.*


A cross-platform Python/Kivy quiz with 15 questions across three categories, randomized question order, 20-second timer, feedback, accuracy and local best scores.

## Windows (Python 3.11 or 3.12)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
```

Build EXE with `scripts\build_windows.bat` in the activated environment. Output: `builds/windows/SmartQuiz.exe`.

## Android (Kali WSL2)

Copy the source into your Linux home directory, excluding Windows virtual environments and build caches. Install compatible Java, Python and Android build dependencies following https://buildozer.readthedocs.io/en/latest/installation.html . In a Linux virtual environment install Buildozer, setuptools and compatible Cython, then run `bash scripts/build_android.sh`. Output: `builds/android/`. Copy the APK back to Windows. This is a debug APK; toolchain compatibility may require adjustments.

## Tests

`python -m unittest discover -s tests -v`

## About the Developer

**Krushna Kale — Aspiring Developer | AI & Technology Enthusiast**

I developed this smart quiz app application to practice Python programming, graphical interface development, reusable application logic and software testing through hands-on development.

<div align="center">

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/krushnakaale)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/krushnakaale/)
[![Instagram](https://img.shields.io/badge/Instagram-E4405F?style=for-the-badge&logo=instagram&logoColor=white)](https://www.instagram.com/krushnakaale/)
[![Portfolio](https://img.shields.io/badge/Portfolio-222222?style=for-the-badge&logo=vercel&logoColor=white)](https://krushnakaale.vercel.app/)

**Learn · Build · Improve**

</div>
