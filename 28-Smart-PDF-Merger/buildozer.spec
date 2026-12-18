[app]
title = PDF Studio
package.name = pdfstudio
package.domain = org.krushnakaale
source.dir = .
source.include_exts = py,png,kv
source.exclude_dirs = tests,screenshots,builds,scripts,.venv,.venv-linux
version = 1.0.0
requirements = python3,kivy,pypdf==5.9.0
orientation = portrait
fullscreen = 0
android.api = 35
android.minapi = 23
android.archs = arm64-v8a
[buildozer]
log_level = 2
warn_on_root = 1
