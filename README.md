<div align="center">

# Python Basic Projects

### 30-Project Learning Series · 9 Projects Available

**Learn Python through practical, beginner-friendly desktop applications built with Python and Kivy.**

[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Kivy](https://img.shields.io/badge/Kivy-GUI-2E8B57?style=for-the-badge)](https://kivy.org/)
[![Available](https://img.shields.io/badge/Available-9_Projects-2563EB?style=for-the-badge)](#project-collection)
[![Goal](https://img.shields.io/badge/Series_Goal-30_Projects-7C3AED?style=for-the-badge)](#project-roadmap)
[![License](https://img.shields.io/badge/License-MIT-22C55E?style=for-the-badge)](LICENSE)

[![Explore Source](https://img.shields.io/badge/Explore_Source-GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/krushnakaale/Python-Basic-Projects)

**Developed by [Krushna Kale](https://github.com/krushnakaale)**

</div>

---

## Overview

**Python Basic Projects** is an ongoing series of small graphical applications created to practice Python fundamentals, application logic, input validation, user interfaces and local data storage.

The repository currently includes **nine source-ready projects**, each with a dedicated folder and documentation. The long-term goal is to build **30 projects**, not to claim that all 30 are complete.

The projects primarily use **Kivy** for their GUI. Where provided, application logic is kept separate from UI code and accompanied by unit tests. Individual projects include Windows executable and Android APK **build configurations or scripts**, but compiled binaries are not included in this repository.

### What this collection focuses on

- Beginner-friendly Python programming and reusable functions.
- Clean graphical interfaces with practical user interactions.
- Data handling, validation, basic persistence and offline utilities.
- Testing application logic independently of the interface.
- Learning to package Python applications for desktop and Android.

## Project Collection

| # | Project | Main features | Source |
| --- | --- | --- | --- |
| 01 | **Calculator** | Arithmetic, history, keyboard input | [View project](01-Calculator/) |
| 02 | **Number Guessing Game** | Difficulty modes, hints, scores | [View project](02-Number-Guessing-Game/) |
| 03 | **Rock Paper Scissors** | Match formats, scores, history | [View project](03-Rock-Paper-Scissors/) |
| 04 | **Password Generator** | Custom character options, copy to clipboard | [View project](04-Password-Generator/) |
| 05 | **Smart To-Do List** | Tasks, priorities, due dates, filters | [View project](05-To-Do-List/) |
| 06 | **Smart Quiz App** | Categories, timed questions, results | [View project](06-Smart-Quiz-App/) |
| 07 | **Smart Digital Clock** | World clock, stopwatch, timer | [View project](07-Smart-Digital-Clock/) |
| 08 | **Smart QR Generator** | Offline QR creation and PNG export | [View project](08-Smart-QR-Generator/) |
| 09 | **Smart Unit Converter** | Eight conversion categories, history | [View project](09-Smart-Unit-Converter/) |

## Project Showcase

The following images are included in the respective project folders. See each project's README for detailed features, configuration and screenshots.

### 01 — Calculator

A dark-themed calculator featuring basic arithmetic, parentheses, square roots, square operations, keyboard support and a scrollable session history.

[Documentation](01-Calculator/README.md) · [Source code](01-Calculator/main.py)

| Calculator | Calculation history |
| --- | --- |
| ![Calculator running with a dark keypad and calculated result](01-Calculator/screenshots/calculator.png) | ![Calculator history view](01-Calculator/screenshots/history.png) |

### 02 — Number Guessing Game

Choose Easy, Medium or Hard difficulty, receive higher/lower hints, review round history and track game statistics.

[Documentation](02-Number-Guessing-Game/README.md) · [Source code](02-Number-Guessing-Game/main.py)

| Higher hint | Winning round |
| --- | --- |
| ![Number guessing game showing higher hint](02-Number-Guessing-Game/docs/screenshots/higher-hint.png) | ![Number guessing game showing a winning result](02-Number-Guessing-Game/docs/screenshots/round-won.png) |

### 03 — Rock Paper Scissors

Play against a randomized computer opponent in best-of-three, best-of-five or best-of-seven matches, with round feedback and local match statistics.

[Documentation](03-Rock-Paper-Scissors/README.md) · [Source code](03-Rock-Paper-Scissors/main.py)

> No screenshot asset is currently tracked for this project. Its README provides the implemented feature details and build instructions.

### 04 — Password Generator

Create passwords with configurable length, character groups and exclusion options. Uses Python's `secrets` module for password generation.

[Documentation](04-Password-Generator/README.md) · [Source code](04-Password-Generator/main.py)

| Generator | Custom settings |
| --- | --- |
| ![Password generator default interface](04-Password-Generator/screenshots/generator-home.png) | ![Password generator custom options](04-Password-Generator/screenshots/generator-custom.png) |

> A password-strength label is only a heuristic. Copied passwords may remain in operating-system clipboard history.

### 05 — Smart To-Do List

Organize personal tasks with priorities, due dates, completion statistics, searching and filters. Data is stored locally as JSON.

[Documentation](05-To-Do-List/README.md) · [Source code](05-To-Do-List/main.py)

| Task overview | Task editor |
| --- | --- |
| ![Smart To-Do List main view](05-To-Do-List/screenshots/todo-home.png) | ![Smart To-Do List task editor](05-To-Do-List/screenshots/todo-editor.png) |

### 06 — Smart Quiz App

Practice quiz questions from three categories with randomized order, a per-question countdown, feedback and saved best scores.

[Documentation](06-Smart-Quiz-App/README.md) · [Source code](06-Smart-Quiz-App/main.py)

| Categories | Questions | Results |
| --- | --- | --- |
| ![Quiz category selection](06-Smart-Quiz-App/screenshots/categories.png) | ![Quiz question view](06-Smart-Quiz-App/screenshots/question.png) | ![Quiz results](06-Smart-Quiz-App/screenshots/results.png) |

### 07 — Smart Digital Clock

A multi-tool clock featuring local time, world time, a stopwatch with laps and a countdown timer. Theme settings are saved locally.

[Documentation](07-Smart-Digital-Clock/README.md) · [Source code](07-Smart-Digital-Clock/main.py)

| Digital clock | World clock |
| --- | --- |
| ![Smart Digital Clock local time](07-Smart-Digital-Clock/screenshots/clock.png) | ![Smart Digital Clock world times](07-Smart-Digital-Clock/screenshots/world-clock.png) |
| Stopwatch | Countdown timer |
| ![Stopwatch with lap time](07-Smart-Digital-Clock/screenshots/stopwatch.png) | ![Countdown timer running](07-Smart-Digital-Clock/screenshots/timer.png) |

> Countdown feedback is visual; background alarm support is not implemented.

### 08 — Smart QR Generator

Generate QR codes offline for text, websites, email, phone and Wi-Fi information, then preview and export PNG images.

[Documentation](08-Smart-QR-Generator/README.md) · [Source code](08-Smart-QR-Generator/main.py)

| Text QR | Website QR | Email QR |
| --- | --- | --- |
| ![Example text QR code](08-Smart-QR-Generator/examples/text.png) | ![Example website QR code](08-Smart-QR-Generator/examples/website.png) | ![Example email QR code](08-Smart-QR-Generator/examples/email.png) |

> Wi-Fi QR codes can contain credentials. Share generated images only with intended recipients.

### 09 — Smart Unit Converter

An offline conversion tool covering length, weight, temperature, area, volume, speed, time and digital storage, with live results and a saved history.

[Documentation](09-Smart-Unit-Converter/README.md) · [Source code](09-Smart-Unit-Converter/main.py)

![Actual Python conversion demo and test output](09-Smart-Unit-Converter/screenshots/actual-output.png)

> The tracked image shows real **terminal conversion and test output**, not the Kivy GUI. The project documentation notes that GUI execution was not verified in its authoring environment.

## Quick Start

### Requirements

- A compatible Python installation (Python **3.11 or 3.12** is recommended for many of the Kivy projects).
- `pip`, with internet access when installing dependencies.
- Windows for the documented desktop workflow.
- Linux or WSL2 plus the Android build toolchain for optional APK builds.

### 1. Clone the repository

```powershell
git clone https://github.com/krushnakaale/Python-Basic-Projects.git
cd Python-Basic-Projects
```

### 2. Open a project

For example, run the calculator on Windows:

```powershell
cd 01-Calculator
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

If Python 3.12 is not installed, use an available compatible version and check the project's README for version-specific guidance.

To run another project, return to the repository root and use that project's folder name. Each project has its own `requirements.txt` and setup documentation.

### 3. Run unit tests

From an individual project directory:

```powershell
py -m unittest discover -s tests -v
```

Tests focus primarily on the project logic. They do not replace manual GUI and packaging tests.

## Windows EXE & Android APK

Many project directories contain:

| File or folder | Purpose |
| --- | --- |
| `scripts/build_windows.bat` | Build a Windows executable with PyInstaller |
| `scripts/build_android.sh` | Run the Android packaging process |
| `buildozer.spec` | Configure Buildozer packaging |
| `builds/windows/` | Intended executable output directory |
| `builds/android/` | Intended APK output directory |

**Important:** The output folders contain placeholders in the repository, **not prebuilt `.exe` or `.apk` downloads**. You need to install the required toolchains, run the build scripts and verify the resulting applications on your target devices.

For Android builds, use a Linux filesystem and a compatible Buildozer/Android SDK/NDK setup. Kali Linux on WSL2 can need additional adjustments. Follow the [official Buildozer installation guide](https://buildozer.readthedocs.io/en/latest/installation.html) and each project's README.

## Repository Structure

```text
Python-Basic-Projects/
├── 01-Calculator/
├── 02-Number-Guessing-Game/
├── 03-Rock-Paper-Scissors/
├── 04-Password-Generator/
├── 05-To-Do-List/
├── 06-Smart-Quiz-App/
├── 07-Smart-Digital-Clock/
├── 08-Smart-QR-Generator/
├── 09-Smart-Unit-Converter/
├── LICENSE
└── README.md
```

A typical project contains:

```text
Project-Name/
├── main.py                 # Kivy application
├── *_logic.py              # Pure-Python logic, where included
├── requirements.txt
├── tests/
├── screenshots/            # Where available
├── scripts/                # Packaging scripts, where included
├── buildozer.spec
├── builds/
└── README.md
```

## Project Roadmap

<kbd>09 / 30 source-ready projects</kbd>

The collection is planned as a **30-project series**. Projects 01–09 are present in the tracked repository; future entries are not represented as finished work.

Upcoming projects will continue the same learning-first approach: practical Python applications, clean UI, maintainable logic, meaningful documentation and tests where applicable.

## License

This repository contains a root [MIT License](LICENSE). See individual projects for their own documentation and any additional dependency licensing requirements.

## About the Developer

**Krushna Kale — Software Developer & Technology Enthusiast**

I build practical applications to improve my programming, problem-solving and software design skills. Through this project series, I am exploring Python, graphical interfaces, reusable logic, automated testing and cross-platform application packaging.

My goal is to create straightforward, useful projects while improving code quality and learning through hands-on development.

**Focus areas:** Python · GUI Applications · Automation · Software Development · Testing

<div align="center">

### Connect With Me

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/krushnakaale)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/krushnakaale/)
[![Instagram](https://img.shields.io/badge/Instagram-E4405F?style=for-the-badge&logo=instagram&logoColor=white)](https://www.instagram.com/krushnakaale/)
[![Portfolio](https://img.shields.io/badge/Portfolio-222222?style=for-the-badge&logo=vercel&logoColor=white)](https://krushnakaale.vercel.app/)

---

**Learn · Build · Improve**

*Developed by Krushna Kale*

</div>
