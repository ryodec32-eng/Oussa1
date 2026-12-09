# وادي المعرفة التعليمي | Wadi Al-Ma'rifa

تطبيق تعليمي تفاعلي مطوّر بلغة **Python** وإطار العمل **Kivy**، يهدف إلى تقديم محتوى تعليمي مبسط وممتع موجه للأجهزة العاملة بنظام **Android**.

---

## روابط التحميل والمشروع

* **تحميل نسخة Android (APK):**
  * [تحميل أحدث إصدار (GitHub Releases)](https://github.com/ryodec32-eng/Oussa1/releases)
  * [تحميل ملف APK من آخر بناء ناجح (GitHub Actions Artifacts)](https://github.com/ryodec32-eng/Oussa1/actions)
  * *رابط مباشر لملف APK (اختياري):* `[أضف هنا الرابط المباشر لملف .apk عند رفعه]`
* **الصفحة الرئيسية للمستودع:** [https://github.com/ryodec32-eng/Oussa1](https://github.com/ryodec32-eng/Oussa1)

---

## المميزات
* واجهة مستخدم بسيطة ومتجاوبة مناسبة للهواتف الذكية.
* محتوى تعليمي تفاعلي مبني بلغة Python.
* بناء تلقائي لحزمة التثبيت (`APK`) عبر **GitHub Actions** باستخدام **Buildozer**.

---

## هيكل المشروع
* `main.py` — الملف الرئيسي لتشغيل واجهة ومنطق التطبيق.
* `buildozer.spec` — ملف إعدادات التغليف وبناء نسخة Android APK.
* `.github/workflows/build_apk.yml` — مسار البناء التلقائي على GitHub Actions.

---

## طريقة التشغيل والبناء

### 1. التشغيل المحلي (Python)
```bash
pip install kivy
python main.py

