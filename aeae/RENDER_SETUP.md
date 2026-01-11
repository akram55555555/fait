# إعداد النشر على Render

## المشكلة
Render/Railpack يبني من جذر الريبو فقط، وإذا كان المشروع داخل مجلد فرعي (مثل `1919/`)، فإن Render لا يكتشف `app.py` ولا `Procfile` ولا `requirements.txt`.

```
./
└── aeae/
    ├── app.py
    ├── requirements.txt
    ├── Procfile
    └── ...
```

**الرسالة الخطأ**: "لم يتم العثور على start.sh" أو "لم يستطع تحديد كيفية بناء التطبيق"

---

## الحل - خياران

### ✅ الخيار 1: نقل الملفات إلى جذر الريبو (مُوصى به)

هذا الخيار **الأسهل والأكثر موثوقية**. نقل جميع ملفات المشروع من `1919/` إلى جذر الريبو:

1. **في الريبو على GitHub:**
   - انقل جميع الملفات من `1919/` إلى الجذر `.`
   - احذف مجلد `1919/` الفارغ (أو احتفظ به إذا كان يحتوي على ملفات أخرى)

2. **في Render:**
   - اذهب إلى **Settings → Build & Deploy**
   - **احذف Root Directory** (اتركه فارغاً) أو ضع `.`
   - **Build Command**: `pip install -r requirements.txt` (أو اتركه فارغاً ليستخدم Procfile)
   - **Start Command**: `gunicorn app:app --bind 0.0.0.0:$PORT` (أو اتركه فارغاً ليستخدم Procfile)

3. **أضف متغيرات البيئة** (راجع القسم أدناه)

4. **Redeploy**: اضغط على **Manual Deploy** → **Deploy latest commit**

**مميزات هذا الخيار:**
- ✅ أسهل في الإدارة
- ✅ Render يتعرف تلقائياً على Python و Procfile
- ✅ لا يحتاج لإعدادات خاصة
- ✅ يعمل مع جميع خدمات النشر الأخرى (Railway, Heroku, إلخ)

---

### الخيار 2: ضبط Root Directory في Render

إذا لم تستطع نقل الملفات إلى الجذر (مثلاً إذا كان مجلد `1919/` يحتوي على ملفات أخرى مهمة):

#### الطريقة 2أ: تعديل الخدمة الحالية

1. اذهب إلى: **Render Dashboard → الخدمة → Settings → Build & Deploy**

2. **Root Directory**
   ```
   1919
   ```
   ⚠️ **مهم جداً**: 
   - ضع `1919` بالضبط (بدون `/` في البداية أو النهاية)
   - إذا لم يظهر خيار Root Directory أو لا ينحفظ، استخدم الطريقة 2ب

3. **Build Command**
   ```bash
   pip install -r requirements.txt
   ```

4. **Start Command**
   ```bash
   gunicorn app:app --bind 0.0.0.0:$PORT
   ```

5. **Redeploy**: اذهب إلى **Manual Deploy** → **Deploy latest commit**

---

#### الطريقة 2ب: إنشاء خدمة جديدة (إذا لم يظهر Root Directory)

إذا لم يظهر خيار **Root Directory** في الإعدادات أو لا ينحفظ:

1. **احذف الخدمة الحالية** (إن أمكن)

2. أنشئ **Web Service جديد** من نفس الريبو

3. **خلال الإنشاء** (قبل النشر):
   - **Root Directory**: `1919`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app --bind 0.0.0.0:$PORT`

4. أكمل إنشاء الخدمة

---

## متغيرات البيئة المطلوبة

⚠️ **لا تنسى إضافة متغيرات البيئة!**

اذهب إلى: **Render Dashboard → مشروعك → Environment**

### المتغيرات المطلوبة:

#### 1. SECRET_KEY (مطلوب)
```
SECRET_KEY=your-secret-key-here-change-in-production
```
**مهم**: استبدل `your-secret-key-here-change-in-production` بمفتاح سري قوي وعشوائي.

**لإنشاء مفتاح سري قوي:**
```python
import secrets
print(secrets.token_hex(32))
```

أو استخدم:
```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

#### 2. PORT (اختياري)
```
PORT=10000
```
⚠️ **ملاحظة**: Render يضيف متغير `PORT` تلقائياً، لكن يمكنك تحديده يدوياً إذا أردت.

---

## ملخص الخطوات السريعة

1. ✅ **Root Directory**: `1919`
2. ✅ **Build Command**: `pip install -r requirements.txt`
3. ✅ **Start Command**: `gunicorn app:app --bind 0.0.0.0:$PORT`
4. ✅ **Environment Variables**: أضف `SECRET_KEY` (مطلوب)
5. ✅ **Redeploy**: اضغط على Redeploy بعد التعديلات

---

## التحقق من النشر

بعد النشر الناجح، يجب أن ترى:
- ✅ Build succeeded
- ✅ Deploy succeeded
- ✅ Service is live

---

---

## استكشاف الأخطاء

### إذا استخدمت الخيار 1 (نقل الملفات إلى الجذر):
1. تأكد من وجود `app.py` و `requirements.txt` و `Procfile` في جذر الريبو
2. تأكد من إضافة `SECRET_KEY` في Environment Variables
3. تأكد من أن Root Directory فارغ أو `.`
4. راجع سجلات البناء (Build Logs) للبحث عن أخطاء

### إذا استخدمت الخيار 2 (Root Directory):
1. تأكد من أن Root Directory = `1919` (بدون `/` في البداية)
2. تأكد من وجود `requirements.txt` و `app.py` في مجلد `1919/`
3. تأكد من إضافة `SECRET_KEY` في Environment Variables
4. راجع سجلات البناء (Build Logs) للبحث عن أخطاء
5. **نصيحة**: جرب الخيار 1 إذا استمرت المشاكل

---

## ملخص سريع

### الخيار 1 (مُوصى به) - نقل الملفات إلى الجذر:
- ✅ نقل الملفات من `1919/` إلى `.` في الريبو
- ✅ Root Directory = فارغ أو `.`
- ✅ Render يتعرف تلقائياً على المشروع

### الخيار 2 - استخدام Root Directory:
- ⚠️ Root Directory = `1919`
- ⚠️ Build Command = `pip install -r requirements.txt`
- ⚠️ Start Command = `gunicorn app:app --bind 0.0.0.0:$PORT`