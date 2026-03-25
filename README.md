<div align="center">

#  StudyTrack

### منصة ذكية لإدارة المهام والمقررات الدراسية

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-2.3.3-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com)
[![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://sqlite.org)
[![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-7952B3?style=for-the-badge&logo=bootstrap&logoColor=white)](https://getbootstrap.com)
[![CS50x](https://img.shields.io/badge/CS50x-المشروع%20النهائي-CC0000?style=for-the-badge&logo=harvard&logoColor=white)](https://cs50.harvard.edu/x)

*المشروع النهائي لكورس CS50x من جامعة هارفارد*

</div>

---

##  عن المشروع

**StudyTrack** هو تطبيق ويب متكامل يساعد الطلاب على تنظيم حياتهم الدراسية. يوفر بيئة مركزية لإدارة المقررات والمهام والملاحظات، مع لوحة تحكم تعرض مستوى التقدم والإنجاز بشكل مرئي.

**رابط الفيديو التعريفي:** [مشاهدة العرض](#) <!-- أضف رابط YouTube هنا -->

---

##  الميزات

| الميزة | الوصف |
|--------|--------|
|  **تسجيل الدخول والتسجيل** | نظام مصادقة آمن مع تشفير كلمات المرور |
|  **إدارة المقررات** | إضافة وتعديل وحذف المقررات مع تخصيص اللون |
|  **إدارة المهام** | تتبع المهام بالأولوية (منخفضة / متوسطة / عالية) والحالة |
|  **الملاحظات** | إنشاء ومشاركة الملاحظات مع مستخدمين آخرين |
|  **إحصائيات التقدم** | لوحة تحكم بصرية تعرض نسب الإنجاز |
|  **الملف الشخصي** | تعديل الصورة الشخصية والبيانات الذاتية |

---

##  هيكل المشروع

```
studytrack/
├── app.py              # إنشاء وضبط تطبيق Flask
├── config.py           # إعدادات بيئات التشغيل
├── run.py              # نقطة تشغيل التطبيق
├── requirements.txt    # المكتبات المطلوبة
│
├── models/             # نماذج قاعدة البيانات
│   ├── user.py         # نموذج المستخدم
│   ├── course.py       # نموذج المقرر
│   ├── task.py         # نموذج المهمة
│   ├── note.py         # نموذج الملاحظة
│   └── sharing.py      # نموذج مشاركة الملاحظات
│
├── routes/             # مسارات التطبيق
│   ├── auth.py         # الدخول والتسجيل والملف الشخصي
│   ├── main.py         # الصفحة الرئيسية والإحصائيات
│   ├── courses.py      # عمليات المقررات
│   ├── tasks.py        # عمليات المهام
│   └── notes.py        # عمليات الملاحظات والمشاركة
│
├── forms/              # نماذج WTForms مع التحقق
├── templates/          # قوالب HTML (Jinja2)
└── static/             # ملفات CSS وJS والصور
```

---

##  تشغيل المشروع

### المتطلبات
- Python 3.10+
- Git

### خطوات التثبيت

```bash
# 1. استنساخ المستودع
git clone https://github.com/EyadAbduljalil/study-track.git
cd study-track

# 2. إنشاء البيئة الافتراضية
py -m venv venv

# تفعيل البيئة على Windows
venv\Scripts\activate

# 3. تثبيت المكتبات
py -m pip install -r requirements.txt

# 4. إنشاء ملف البيئة
# أنشئ ملف .env وأضف:
# SECRET_KEY=your-secret-key-here

# 5. تشغيل التطبيق
py run.py
```

افتح المتصفح على: **http://127.0.0.1:5000**

---

##  إعداد متغيرات البيئة

أنشئ ملف `.env` في مجلد المشروع:

```env
SECRET_KEY=ضع-هنا-مفتاحاً-سرياً-طويلاً-وعشوائياً
DATABASE_URL=sqlite:///studytrack.db
```

>  **تحذير:** لا ترفع ملف `.env` على GitHub أبداً. يحتوي على بيانات حساسة.

---

##  الأمان

- **تشفير كلمات المرور** بخوارزمية PBKDF2-HMAC-SHA256 عبر Werkzeug
- **حماية CSRF** لجميع النماذج عبر Flask-WTF
- **التحقق من ملكية الموارد** في كل عملية تعديل أو حذف
- **التحقق من المدخلات** على مستوى الخادم في كل نموذج
- **مبدأ أقل الصلاحيات** — كل مستخدم يصل فقط لبياناته

---

##  التقنيات المستخدمة

### الواجهة الخلفية (Backend)
| التقنية | الاستخدام |
|---------|-----------|
| Flask 2.3 | إطار العمل الرئيسي |
| SQLAlchemy 2.0 | التعامل مع قاعدة البيانات |
| Flask-Login | إدارة جلسات المستخدمين |
| Flask-WTF | نماذج آمنة مع حماية CSRF |
| Werkzeug | تشفير كلمات المرور |
| SQLite | قاعدة البيانات |

### الواجهة الأمامية (Frontend)
| التقنية | الاستخدام |
|---------|-----------|
| Bootstrap 5.3 RTL | تصميم متجاوب مع دعم العربية |
| Font Awesome 6 | الأيقونات |
| Vanilla JavaScript | التفاعلية |
| Jinja2 | محرك القوالب |

---

## 🗺️ التطوير المستقبلي

- [ ] إشعارات بريدية للمهام المقتربة من موعد التسليم
- [ ] تصدير البيانات بصيغة PDF أو Excel
- [ ] دعم المجموعات الدراسية والتعاون
- [ ] تطبيق جوال بـ React Native
- [ ] مزامنة مع Google Calendar
- [ ] وضع مظهر فاتح / داكن

---

##  المطور

**إياد عبدالجليل**

[![GitHub](https://img.shields.io/badge/GitHub-EyadAbduljalil-181717?style=flat-square&logo=github)](https://github.com/EyadAbduljalil)

---

##  الترخيص

هذا المشروع مرخص تحت رخصة [MIT](LICENSE) — مفتوح المصدر للجميع.

---

<div align="center">

*صمم ضمن متطلبات كورس CS50x من Harvard University*

**هذا كان CS50x.**
</div>
