[app]
title = Pixel Studio
package.name = pixelstudio
package.domain = org.krushnakaale
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
source.exclude_dirs = tests,screenshots,scripts,builds,.venv,.venv-linux
version = 1.0
requirements = python3,kivy,pillow
orientation = portrait
android.api = 35
android.minapi = 24
android.archs = arm64-v8a
[buildozer]
log_level = 2
warn_on_root = 1
