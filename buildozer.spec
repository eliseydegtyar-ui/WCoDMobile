[app]
title = Worms Call of Duty
package.name = wormscod
package.domain = org.elisey
source.dir = .
source.include_exts = py,json
version = 1.2

requirements = python3,pygame-ce
p4a.branch = v2024.01.21
p4a.local_recipes = ./p4a-recipes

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

