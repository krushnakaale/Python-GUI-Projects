[app]
title = Smart Unit Converter
package.name = smartunitconverter
package.domain = com.krushnakaale
source.dir = .
source.include_exts = py,kv,png,json
source.exclude_dirs = tests,scripts,screenshots,builds,.venv,.venv-linux,dist,build,.git
version = 1.0.0
requirements = python3,kivy
orientation = portrait
fullscreen = 0
android.api = 35
android.minapi = 23
android.archs = arm64-v8a, armeabi-v7a
[buildozer]
log_level = 2
warn_on_root = 1
