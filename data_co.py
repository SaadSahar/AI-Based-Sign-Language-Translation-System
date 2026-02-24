import os
import cv2
import mediapipe as mp
import numpy as np
import sys

# تعطيل رسائل TensorFlow
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'

# تغيير ترميز الإخراج إلى UTF-8 (للتعامل مع اللغة العربية)
sys.stdout.reconfigure(encoding='utf-8')

# تهيئة MediaPipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(static_image_mode=False, min_detection_confidence=0.7)

# تحديد مسار البيانات
DATA_DIR = 'D:\\img'

if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

# عدد الفئات والصور لكل فئة
number_of_classes = 3
dataset_size = 300

# فتح الكاميرا
cap = cv2.VideoCapture(0)

# التحقق من أن الكاميرا تعمل
if not cap.isOpened():
    print("خطأ: لا يمكن فتح الكاميرا.")
    exit()

for class_name in range(number_of_classes):
    class_dir = os.path.join(DATA_DIR, str(class_name))
    if not os.path.exists(class_dir):
        os.makedirs(class_dir)

    print(f'Collecting data for class {class_name}')

    done = False
    while True:
        ret, frame = cap.read()
        frame = cv2.flip(frame, 1)
        if not ret:
            print("خطأ: لا يمكن قراءة الإطار من الكاميرا.")
            break

        # عرض رسالة "Ready?" على الشاشة
        cv2.putText(frame, 'Ready? Press "Q" ! :)', (100, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.3, (0, 255, 0), 3, cv2.LINE_AA)
        cv2.imshow('frame', frame)

        if cv2.waitKey(1) == ord('q'):
            break

    counter = 0
    while counter < dataset_size:
        ret, frame = cap.read()
        frame = cv2.flip(frame, 1)
        if not ret:
            print("خطأ: لا يمكن قراءة الإطار من الكاميرا.")
            break

        # تحويل الإطار إلى RGB
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = hands.process(frame_rgb)

        if results.multi_hand_landmarks:
            hand_landmarks = results.multi_hand_landmarks[0]  # نأخذ أول يد فقط
            landmarks = hand_landmarks.landmark

            # حساب المسافة بين الإبهام (landmark 0) والسابعة (landmark 5) كمرجع
            x_thumb = landmarks[0].x
            y_thumb = landmarks[0].y
            x_index = landmarks[5].x
            y_index = landmarks[5].y

            ref_distance = np.sqrt((x_thumb - x_index) ** 2 + (y_thumb - y_index) ** 2)

            # --- طباعة المسافة المرجعية ---
            print(f"المسافة المرجعية (Thumb to Index): {ref_distance:.4f}")

            # --- تطبيع الإحداثيات بناءً على المسافة المرجعية ---
            normalized_landmarks = []
            for i in range(len(landmarks)):
                x = landmarks[i].x
                y = landmarks[i].y
                normalized_landmarks.append(x / ref_distance)
                normalized_landmarks.append(y / ref_distance)

            # --- هنا يمكنك استخدام normalized_landmarks لتدريب النموذج لاحقًا ---
            # --- سنحفظ فقط الإحداثيات المعاد تطبيدها ---
            # سيتم تخزينها في ملف بصيغة numpy أو pickle لاحقًا

        # --- التقاط الصورة ---
        p = os.path.join(class_dir, f'{counter}.jpg')
        cv2.imwrite(p, frame)
        print(f'Saved image {counter} for class {class_name}')
        counter += 1

        # --- عرض الإطار ---
        cv2.imshow('frame', frame)
        cv2.waitKey(1)

# --- تنظيف وإنهاء ---
cap.release()
cv2.destroyAllWindows()