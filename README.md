# AI-Based Sign Language Translation System - نظام ترجمة لغة الإشارة ثنائي الاتجاه

نظام ذكي لترجمة لغة الإشارة بشكل ثنائي الاتجاه، يتيح للصم التفاعل مع الآخرين من خلال الكاميرا.

## المميزات | Features

### إشارة إلى نص (Sign to Text)
- التعرف على إيماءات لغة الإشارة عبر الكاميرا
- تحويل الإشارات إلى نص مقروء
- استخدام MediaPipe لتتبع اليد

### نص إلى إشارة (Text to Sign)
- تحويل الكلام المنطوق إلى صور إشارات
- عرض صور الإشارات المقابلة للكلمات
- دعم التفاعل الصوتي

## المتطلبات | Requirements

- Python 3.8+
- OpenCV
- MediaPipe
- scikit-learn
- SpeechRecognition

## التثبيت | Installation

```bash
# استنساخ المستودع
git clone https://github.com/SaadSahar/AI-Based-Sign-Language-Translation-System.git
cd AI-Based-Sign-Language-Translation-System

# إنشاء بيئة افتراضية
python -m venv .venv

# تفعيل البيئة
# Windows:
.venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate

# تثبيت المتطلبات
pip install -r requirements.txt
```

## هيكل المشروع | Project Structure

```
AI-Based-Sign-Language-Translation-System/
├── main.py                    # نقطة الدخول الرئيسية
├── collect_data.py            # جمع بيانات التدريب
├── extract_features.py        # استخراج معالم اليد
├── train_model.py             # تدريب النموذج
├── recognize_signs.py         # التعرف على الإشارات
├── speech_to_sign.py          # تحويل الكلام إلى إشارة
├── config.py                  # الإعدادات
├── data/
│   ├── models/                # النماذج المدربة
│   │   └── model.p
│   └── sign_images/           # صور الإشارات
│       ├── hi/
│       ├── come/
│       └── stop/
├── requirements.txt
└── README.md
```

## الاستخدام | Usage

### 1. جمع بيانات التدريب

```bash
python collect_data.py
```

- اضغط `Q` لبدء التسجيل لكل فئة
- قم بعمل الإشارة أمام الكاميرا

### 2. استخراج المعالم

```bash
python extract_features.py
```

### 3. تدريب النموذج

```bash
python train_model.py
```

### 4. التعرف على الإشارات

```bash
python recognize_signs.py
```

### 5. تحويل الكلام إلى إشارة

```bash
python speech_to_sign.py
```

## الإشارات المدعومة | Supported Signs

| الإشارة | المعنى |
|---------|--------|
| hi | مرحباً |
| come | تعال |
| stop | توقف |

## آلية العمل | How It Works

### Sign to Text:
1. التقاط صورة من الكاميرا
2. اكتشاف معالم اليد باستخدام MediaPipe
3. تطبيع الإحداثيات
4. التنبؤ بالإشارة باستخدام Random Forest
5. عرض النص المقابل

### Speech to Sign:
1. التقاط الصوت من الميكروفون
2. تحويل الكلام إلى نص
3. البحث عن صورة الإشارة المقابلة
4. عرض الصورة

## إضافة إشارات جديدة | Adding New Signs

1. أضف المجلد الجديد في `data/sign_images/`
2. حدث `LABELS_DICT` في `config.py`
3. أعد جمع البيانات وتدريب النموذج

## الترخيص | License

MIT License
