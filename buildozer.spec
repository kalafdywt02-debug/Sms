[app]
title = SMS Sender
package.name = smssender
package.domain = org.test
source.dir = .
source.include_exts = py
version = 1.0
requirements = python3,kivy,plyer
orientation = portrait
fullscreen = 0
android.permissions = READ_SMS,INTERNET
android.api = 33
android.minapi = 21
android.sdk = 33
android.ndk = 25b
android.ndk_api = 21
p4a.bootstrap = default
p4a.archs = armeabi-v7a,arm64-v8a,x86,x86_64
log_level = 2
wheels_host_python = 3.11
wheels_python_name = python3

[buildozer]
log_level = 2
warn_on_root = 0
