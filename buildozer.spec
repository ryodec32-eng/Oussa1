[app]

# اسم التطبيق الظاهر على الهاتف
title = وادي المعرفة

# اسم الحزمة الفريد
package.name = wadialmaarifa
package.domain = org.educational.kids

# مجلد الكود المصدر
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,json,ttf

# إصدار التطبيق
version = 1.0.0

# المتطلبات البرمجية (تشمل دعم تشكيل واتجاه العربية)
requirements = python3,kivy==2.3.0,arabic_reshaper,python-bidi

# الاتجاه المفضل للشاشة (طولي مناسب للهاتف)
orientation = portrait

# إعدادات الأندرويد
fullscreen = 0
android.permissions = WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE
android.api = 34
android.minapi = 21
android.ndk = 25b
android.build_tools_version = 34.0.0
android.accept_sdk_license = True
android.archs = arm64-v8a,armeabi-v7a

# بناء حزمة AAB للنشر على Google Play وحزمة APK للتجربة المباشرة
android.release_artifact = aab

[buildozer]
log_level = 2
warn_on_root = 0
