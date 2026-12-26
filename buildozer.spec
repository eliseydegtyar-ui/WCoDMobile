[app]
title = Worms Call of Duty
package.name = wormscod
package.domain = org.elisey
source.dir = .
source.include_exts = py,json
version = 1.2

# p4a master uses Python 3.11 + pygame 2.6.1 (fixes longintrepr.h)
requirements = python3,pygame
p4a.branch = master

orientation = landscape
fullscreen = 1

android.permissions = 
android.api = 33
android.minapi = 21
android.ndk = 25b
android.archs = arm64-v8a
android.allow_backup = True

[buildozer]
log_level = 2
warn_on_root = 1
