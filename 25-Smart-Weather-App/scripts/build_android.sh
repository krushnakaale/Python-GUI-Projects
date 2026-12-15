#!/usr/bin/env bash
set -e
cd "$(dirname "$0")/.."
buildozer android debug
mkdir -p builds/android
cp bin/*.apk builds/android/
