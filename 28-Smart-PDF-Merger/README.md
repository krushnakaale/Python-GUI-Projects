<div align="center">

# PDF Studio — Smart PDF Merger

### Python Basic Projects · Project 28

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org/)
[![Kivy](https://img.shields.io/badge/Kivy-GUI-2E8B57?style=for-the-badge)](https://kivy.org/)

**Developed by Krushna Kale**

</div>

---

## Real Output Screenshots

| Default screen | Merged PDF screen |
| --- | --- |
| <img src="screenshots/default-screen.png" alt="Default GUI screen" width="340"> | <img src="screenshots/merged-screen.png" alt="Merged PDF GUI screen" width="340"> |

*Captured directly from the running Kivy desktop application.*

Project 28 | Python Basic Projects

Offline Python/Kivy PDF merger (**PDF Studio**) powered by `pypdf`. Select multiple `.pdf` files from the file browser, queue them into the merge list, reorder documents with `Up` / `Down`, remove unwanted entries and merge into a new PDF saved inside the application's `exports/` directory. Existing output files are never overwritten, and encrypted PDFs are rejected. PDF inspection and merge logic are independent of the interface and covered by automated unit tests.

## Features

- Multi-select `.pdf` file chooser (`FileChooserListView`) with per-file page counts (`page_count`).
- Queue ordering controls (`Up`, `Down`, `Remove`) in a document spinner showing file order and page counts.
- Safe output writing via temporary file + exclusive create (`xb`) in `exports/<filename>`, never overwriting existing files or input PDFs.
- Rejects encrypted or invalid PDFs and reports clear error messages in the status bar.

## Limitations

- Large PDF files may briefly block the UI while merging synchronously.
- Android shared storage access is not implemented; use accessible filesystem files only.
- Compiled Windows and Android binaries are not included.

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

With the virtual environment active, run `scripts\build_windows.bat`. Output: `builds/windows/PDFStudio.exe`.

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
