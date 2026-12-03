[app]
title = Smart Dice Simulator
package.name = smartdice
package.domain = org.krushnakaale
source.dir = .
source.include_exts = py,png,kv
source.exclude_dirs = tests,scripts,screenshots,builds,.venv,.venv-linux
version = 1.0.0
requirements = python3,kivy==2.3.1
orientation = portrait
fullscreen = 0
android.archs = arm64-v8a
[buildozer]
log_level = 2
warn_on_root = 1
