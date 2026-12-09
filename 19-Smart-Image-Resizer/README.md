<div align="center">

# Pixel Studio — Smart Image Resizer

### Python Basic Projects · Project 19

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org/)
[![Kivy](https://img.shields.io/badge/Kivy-GUI-2E8B57?style=for-the-badge)](https://kivy.org/)

**Developed by Krushna Kale**

</div>

---

## Real Output Screenshots

| Default screen | Resized image screen |
| --- | --- |
| <img src="screenshots/default-screen.png" alt="Default GUI screen" width="340"> | <img src="screenshots/resized-screen.png" alt="Resized image GUI screen" width="340"> |

*Captured directly from the running Kivy desktop application.*

Project 19 | Python Basic Projects

Offline Python/Kivy image resizer (**Pixel Studio**) powered by Pillow with a dark slate interface, before/after image previews, aspect-ratio preservation, percentage scaling, format conversion (`PNG`, `JPG`, `WEBP`) and quality control (`1–100`). Resized outputs are saved with unique filenames inside the application's `exports` folder. Image resizing and dimension logic are independent of the interface and covered by automated unit tests.

## Features

- Pick `PNG`, `JPG`, `JPEG` or `WEBP` images with automatic EXIF orientation handling and side-by-side before/after previews.
- Resize by target `Width` and `Height` (`1–8000` px) or percentage scaling (`Apply %`), with optional `Maintain aspect ratio`.
- Convert between `PNG`, `JPG` and `WEBP` with configurable quality (`1–100`; affects `JPG`/`WEBP`, not `PNG`).
- Automatically flattens transparency onto a white background when exporting to `JPG`/`JPEG`.
- Displays original vs. output dimensions and file size (`KB`) after saving to `exports/`.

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

With the virtual environment active, run `scripts\build_windows.bat`. Output: `builds/windows/PixelStudio.exe`.

## Android APK (WSL Kali Linux)

Use a Linux filesystem copy of the project, excluding Windows virtual environments and build outputs. Install compatible Python, JDK 17 and Android build dependencies first; Kali rolling packages may require adjustments. See [Buildozer installation](https://buildozer.readthedocs.io/en/latest/installation.html).

```bash
python3 -m venv .venv-linux
source .venv-linux/bin/activate
pip install buildozer setuptools 'cython<3'
bash scripts/build_android.sh
```

Output: `builds/android/`. Android scoped storage may restrict file chooser access; a native document picker is not implemented. Copy APK back to Windows if needed.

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
