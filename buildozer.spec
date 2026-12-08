[app]

title = Wadi Al-Maarifa
package.name = wadialmaarifa
package.domain = org.wadialmaarifa

source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas,ttf
source.exclude_dirs = tests,bin,.github,.git

version = 0.1
requirements = python3,kivy
orientation = portrait
fullscreen = 0

android.presplash_color = #FFFFFF
android.api = 33
android.minapi = 21
android.ndk = 25b
android.debuggable = True
android.archs = arm64-v8a, armeabi-v7a
android.allow_backup = True
android.build_tools_version = 33.0.2
android.accept_sdk_license = True
android.release_artifact = apk
android.debug_artifact = apk

[buildozer]

log_level = 2
warn_on_root = 1
