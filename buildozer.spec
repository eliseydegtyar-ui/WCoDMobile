[app]
title = Worms Call of Duty
package.name = wormscod
package.domain = org.elisey
source.dir = .
source.include_exts = py,json
version = 1.2

# Pin Python 3.11.8 so python-for-android's pygame recipe compiles cleanly
requirements = python3==3.11.8,pygame

orientation = landscape
fullscreen = 1

android.permissions = 
android.api = 33
android.minapi = 21
android.archs = arm64-v8a
android.allow_backup = True

[buildozer]
log_level = 2
warn_on_root = 1
