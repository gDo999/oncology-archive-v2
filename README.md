# AI Oncology Protocol Archive System v2.0 🏥

**نظام ذكي محسّن لأرشفة بروتوكولات الأورام**

> **الإصدار الثاني من النظام مع تحسينات كبيرة جداً**

## ✨ المميزات الرئيسية

- 🤖 **استخراج ذكي للبيانات** - OCR محسّن مع معالجة أخطاء شاملة
- 📊 **لوحة تحكم احترافية** - واجهة مستخدم متقدمة بـ PySide6
- 🔍 **بحث سريع ومتقدم** - البحث عن المرضى والبروتوكولات
- 💾 **أرشفة منظمة تلقائياً** - تنظيم ذكي للملفات
- ✅ **مراجعة يدوية محسّنة** - نظام review قوي
- 📁 **مراقبة المجلدات الفعالة** - معالجة تلقائية آمنة
- 🔐 **أمان محسّن** - validation شامل للبيانات
- 🚀 **أداء عالي جداً** - معالجة الملفات الكبيرة بسرعة

## 🎯 التحسينات الرئيسية في v2.0

| التحسين | الوصف |
|--------|-------|
| ✨ **Unit Tests** | اختبارات شاملة pytest |
| ✨ **Type Hints** | دعم كامل للـ type hints |
| ✨ **Custom Exceptions** | معالجة أخطاء متقدمة |
| ✨ **Validators** | تحقق شامل من البيانات |
| ✨ **Enhanced Logging** | سجلات ملونة تفصيلية |
| ✨ **Fingerprint موحدة** | دالة واحدة فقط |
| ✨ **Resource Management** | تنظيف الموارد الصحيح |
| ✨ **Thread Safety** | عمليات آمنة في Threads |

## 📋 المتطلبات

```bash
Python >= 3.10
```

## 🚀 التثبيت السريع

```bash
# 1. استنساخ المستودع
git clone https://github.com/gDo999/oncology-archive-v2.git
cd oncology-archive-v2

# 2. إنشاء virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# أو
venv\Scripts\activate     # Windows

# 3. تثبيت المتطلبات
pip install -r requirements.txt

# 4. إعداد قاعدة البيانات
python -c "from database.migrations import create_tables; create_tables()"

# 5. تشغيل البرنامج
python main.py
```

## 📁 البنية المحسّنة

```
oncology-archive-v2/
├── core/                      # المنطق الأساسي
│   ├── exceptions.py         # ✨ استثناءات مخصصة
│   ├── fingerprint.py        # ✨ دالة fingerprint موحدة
│   ├── ocr_engine.py         # محرك OCR محسّن
│   ├── ai_extractor.py       # استخراج البيانات الذكي
│   ├── document_processor.py # معالجة المستندات
│   ├── file_manager.py       # إدارة الملفات الآمنة
│   └── watch_folder.py       # مراقبة المجلدات
│
├── database/                  # قاعدة البيانات
│   ├── migrations.py         # إنشاء الجداول
│   ├── models.py             # نماذج البيانات
│   └── operations.py         # العمليات الآمنة
│
├── gui/                       # الواجهة الرسومية
│   ├── main_window.py        # النافذة الرئيسية
│   ├── dashboard.py          # لوحة التحكم
│   ├── search_page.py        # صفحة البحث
│   ├── patients_page.py      # صفحة المرضى
│   ├── review_queue.py       # طابور المراجعة
│   ├── settings_page.py      # صفحة الإعدادات
│   └── styles.py             # الأنماط والألوان
│
├── utils/                     # أدوات مساعدة
│   ├── config.py             # إدارة الإعدادات
│   ├── logger.py             # ✨ سجلات ملونة
│   └── validators.py         # ✨ تحقق من البيانات
│
├── tests/                     # ✨ اختبارات شاملة
│   ├── test_validators.py    # اختبارات التحقق
│   ├── test_fingerprint.py   # اختبارات البصمة
│   └── __init__.py
│
├── main.py                    # نقطة الدخول الرئيسية
├── setup.py                   # ✨ ملف التثبيت
├── requirements.txt           # المتطلبات
├── .gitignore                 # ملفات Git
└── README.md                  # هذا الملف
```

## 🧪 تشغيل الاختبارات

```bash
# تثبيت pytest
pip install pytest pytest-asyncio

# تشغيل جميع الاختبارات
pytest tests/ -v

# مع coverage report
pytest tests/ --cov=core --cov=utils --cov-report=html
```

## 💡 أمثلة الاستخدام

### استخراج البيانات من مستند

```python
from core.document_processor import DocumentProcessor

processor = DocumentProcessor()
result = processor.process("scan.pdf")
print(f"MRN: {result['mrn']}")
print(f"Confidence: {result['confidence']}%")
```

### التحقق من صحة البيانات

```python
from utils.validators import Validators, ValidationError

try:
    Validators.validate_mrn("12345")
    Validators.validate_patient_name("أحمد محمد")
    print("✓ البيانات صحيحة")
except ValidationError as e:
    print(f"✗ خطأ: {e}")
```

### توليد بصمة المريض

```python
from core.fingerprint import patient_fingerprint, verify_patient_match

# توليد بصمة فريدة
fingerprint = patient_fingerprint("12345", "أحمد محمد")

# التحقق من تطابق مريضين
if verify_patient_match("12345", "أحمد", "12345", "أحمد محمد"):
    print("✓ نفس المريض")
```

## 🔧 الإعدادات (config.json)

```json
{
  "patients_dir": "/data/Patients",
  "incoming_dir": "/data/Incoming Scans",
  "unknown_dir": "/data/Unknown Patients",
  "confidence_threshold": 95.0,
  "watch_folder_enabled": true,
  "max_workers": 4,
  "language": "ar"
}
```

## 🐛 استكشاف الأخطاء

### المشكلة: OCR لا يعمل

```bash
# تثبيت PaddleOCR
pip install paddleocr paddlepaddle

# أو Tesseract
pip install pytesseract
```

### المشكلة: خطأ في قاعدة البيانات

```bash
# إعادة إنشاء قاعدة البيانات
python -c "from database.migrations import create_tables; create_tables()"
```

## ✅ المشاكل المحلولة من v1.0

- ✅ **Duplicate fingerprint function** - دالة واحدة موحدة الآن
- ✅ **Poor error handling** - معالجة أخطاء شاملة مع custom exceptions
- ✅ **No input validation** - validation كامل لجميع البيانات
- ✅ **Memory leaks** - تنظيف الموارد بشكل صحيح (cleanup)
- ✅ **Race conditions** - thread-safe operations
- ✅ **No tests** - اختبارات شاملة pytest
- ✅ **Poor logging** - سجلات ملونة وتفصيلية

## 📊 معلومات المشروع

- **الإصدار:** 2.0.0
- **اللغات:** Python 3.10+
- **الترخيص:** MIT
- **المطور:** gDo999
- **آخر تحديث:** 2026-06-26

## 🤝 المساهمة

نرحب بمساهماتك! يرجى:

1. Fork المستودع
2. أنشئ branch جديد (`git checkout -b feature/amazing-feature`)
3. أضف اختبارات لميزتك
4. Commit تغييراتك (`git commit -m 'Add amazing feature'`)
5. Push للـ branch (`git push origin feature/amazing-feature`)
6. افتح Pull Request

## 📝 الملاحظات المهمة

⚠️ **نصائح:**
- استخدم virtual environment دائماً
- قم بعمل backup قبل تحديث النظام
- راجع السجلات في `Logs/app.log` عند حدوث مشاكل
- استخدم GitHub Discussions للأسئلة

## 🔗 الروابط المفيدة

- [GitHub Repository](https://github.com/gDo999/oncology-archive-v2)
- [Issues & Bug Reports](https://github.com/gDo999/oncology-archive-v2/issues)
- [Discussions](https://github.com/gDo999/oncology-archive-v2/discussions)

---

**استمتع باستخدام النظام! 🎉**
