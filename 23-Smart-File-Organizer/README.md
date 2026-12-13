<div align="center">

# File Studio — Smart File Organizer

### Python Basic Projects · Project 23

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org/)
[![Kivy](https://img.shields.io/badge/Kivy-GUI-2E8B57?style=for-the-badge)](https://kivy.org/)

**Developed by Krushna Kale**

</div>

---

## Real Output Screenshots

| Default screen | Scan & preview screen |
| --- | --- |
| <img src="screenshots/default-screen.png" alt="Default GUI screen" width="340"> | <img src="screenshots/preview-screen.png" alt="Scanned file category preview GUI screen" width="340"> |

*Captured directly from the running Kivy desktop application.*

Project 23 | Python Basic Projects

Local Python/Kivy file organizer (**File Studio**) for scanning a folder, previewing file categories, copying or explicitly moving files into an `Organized/` directory, and undoing the last batch via a SHA-256 verified journal (`.file-studio.json`). Existing output filenames are never overwritten (collisions receive numeric suffixes such as `_1`). File classification, scanning, organization and undo logic are independent of the interface and covered by automated unit tests.

## Features

- Scans top-level regular files in a selected folder (skipping hidden dotfiles and symlinks) across seven categories (`Images`, `Videos`, `Documents`, `Audio`, `Archives`, `Code`, `Other`).
- `Scan / Preview` displays per-category counts and file-by-file mappings before making any changes.
- `Copy into categories` and confirmation-protected `Move into categories` organize files into `Organized/<Category>/` without overwriting existing files.
- SHA-256 integrity checks before/after copying and `Undo last batch` (`.file-studio.json`) to safely revert the last copy or move batch.

## Limitations

- Only one batch journal (`.file-studio.json`) is tracked at a time; undo the previous batch before starting another.
- Back up important files before using `Move into categories`; interrupted operations may require manual recovery.
- Android file access is limited to accessible filesystem paths without Storage Access Framework integration.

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

With the virtual environment active, run `scripts\build_windows.bat`. Output: `builds/windows/FileStudio.exe`.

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
