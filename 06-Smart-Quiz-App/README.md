<div align="center">

# Smart Quiz App

### Python Basic Projects · Project 06

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Kivy](https://img.shields.io/badge/Kivy-GUI-2E8B57?style=for-the-badge)](https://kivy.org/)
[![Source](https://img.shields.io/badge/Source_Code-GitHub-181717?style=for-the-badge&logo=github)](https://github.com/krushnakaale/Python-Basic-Projects/tree/main/06-Smart-Quiz-App)

**Developed by Krushna Kale**

</div>

---

## Source-Based UI Preview

![Reconstructed application interface](source-preview.svg)

*Illustrative reconstruction from the Python UI source, not a runtime screenshot. Sample values and layout are approximate. Existing captured outputs below are retained where available.*


A cross-platform Python/Kivy quiz with 15 questions across three categories, randomized question order, 20-second timer, feedback, accuracy and local best scores.

## Actual Output — GUI Screenshots

### Category selection

![Smart Quiz home screen with three categories and their best scores](screenshots/categories.png)

### Quiz question

![Python quiz question with a progress bar, timer, score, and four answer choices](screenshots/question.png)

### Results

![Quiz results showing a score of 5 out of 5 and 100 percent accuracy](screenshots/results.png)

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

**Krushna Kale — Software Developer & Technology Enthusiast**

I developed this smart quiz app application to practice Python programming, graphical interface development, reusable application logic and software testing through hands-on development.

<div align="center">

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/krushnakaale)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/krushnakaale/)
[![Instagram](https://img.shields.io/badge/Instagram-E4405F?style=for-the-badge&logo=instagram&logoColor=white)](https://www.instagram.com/krushnakaale/)
[![Portfolio](https://img.shields.io/badge/Portfolio-222222?style=for-the-badge&logo=vercel&logoColor=white)](https://krushnakaale.vercel.app/)

**Learn · Build · Improve**

</div>
