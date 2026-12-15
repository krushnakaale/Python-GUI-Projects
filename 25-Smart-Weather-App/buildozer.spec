[app]
title = Weather Studio
package.name = weatherstudio
package.domain = in.krushnakaale
source.dir = .
source.include_exts = py,png,json,kv
source.exclude_dirs = tests,screenshots,builds,scripts,.venv,.venv-linux
version = 1.0.0
requirements = python3,kivy,openssl,certifi
orientation = portrait
android.permissions = INTERNET
android.api = 35
android.minapi = 23
[buildozer]
log_level = 2
