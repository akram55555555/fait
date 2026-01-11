# موقع التتبع الجغرافي

موقع لتتبع الموقع الجغرافي للمستخدمين.

## المميزات

- توليد روابط تتبع فريدة
- تتبع الموقع الجغرافي بدقة
- عرض الموقع على خريطة تفاعلية
- جمع معلومات شاملة عن المستخدم (المتصفح، نظام التشغيل، الجهاز)
- واجهة مستخدم حديثة ومتطورة

## متطلبات التشغيل

- Python 3.11+
- Flask
- requests
- user-agents

## التشغيل المحلي

```bash
pip install -r requirements.txt
python app.py
```

الموقع سيكون متاحاً على: http://localhost:5000

## النشر على Railway

1. سجّل دخول إلى [Railway](https://railway.com)
2. أنشئ مشروع جديد
3. اربط مع Git repository أو ارفع الملفات
4. Railway سيتعرف تلقائياً على Python و requirements.txt
5. الموقع سيكون متاحاً على رابط Railway

## النشر على Render

### إذا كان المشروع في جذر الريبو (الحالة الافتراضية):

1. سجّل دخول إلى [Render](https://render.com)
2. أنشئ Web Service جديد
3. اربط مع Git repository
4. Render سيتعرف تلقائياً على Python و `requirements.txt` و `Procfile`
5. في **Environment Variables** أضف:
   - `SECRET_KEY` = مفتاح سري قوي (مطلوب)
   - `PORT` = Render يضيفه تلقائياً (اختياري)
6. اضغط **Deploy**

### ⚠️ إذا كان المشروع في مجلد فرعي (مثل `1919/`) في Git repository:

**لديك خياران:**

#### الخيار 1 (مُوصى به): نقل الملفات إلى جذر الريبو
- انقل جميع الملفات من `1919/` إلى جذر الريبو
- Render سيتعرف تلقائياً على المشروع
- لا حاجة لإعدادات خاصة

#### الخيار 2: ضبط Root Directory في Render
1. في **Settings → Build & Deploy**:
   - **Root Directory**: `1919` (اسم المجلد الفرعي)
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app --bind 0.0.0.0:$PORT`
2. في **Environment Variables** أضف:
   - `SECRET_KEY` = مفتاح سري قوي (مطلوب)

📖 **للمزيد من التفاصيل والخطوات التفصيلية**: راجع ملف `RENDER_SETUP.md`

## الملفات المهمة

- `app.py` - التطبيق الرئيسي
- `requirements.txt` - المتطلبات
- `Procfile` - إعدادات التشغيل على Railway
- `runtime.txt` - إصدار Python
- `templates/` - ملفات HTML
- `static/` - ملفات CSS و JavaScript
- `data/` - مجلد حفظ البيانات (يُنشأ تلقائياً)
