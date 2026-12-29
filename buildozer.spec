[app]
title = Lytty
package.name = lytty
package.domain = org.lytty
source.dir = .
source.include_exts = py,png,jpg,mp3
version = 0.1
requirements = python3,kivy==2.3.0
orientation = landscape
fullscreen = 0
icon.filename = %(source.dir)s/icon.png
android.api = 33
android.minapi = 21
android.ndk = 25b
android.accept_sdk_license = True
p4a.branch = master

[buildozer]
log_level = 2
warn_on_root = 1