import os
import cv2
import mediapipe as mp
import pickle
import numpy as np
import math

# إعداد MediaPipe
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(static_image_mode=True, max_num_hands=1, min_detection_confidence=0.5)

DATA_DIR = 'D:\\img'  # مجلد الصور

data = []
labels = []

for dir_ in os.listdir(DATA_DIR):
    class_path = os.path.join(DATA_DIR, dir_)
    if not os.path.isdir(class_path):
        continue

    for img_path in os.listdir(class_path):
        full_img_path = os.path.join(class_path, img_path)
        img = cv2.imread(full_img_path)
        if img is None:
            continue

        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        results = hands.process(img_rgb)

        if results.multi_hand_landmarks:
            hand_landmarks = results.multi_hand_landmarks[0]  # نأخذ أول يد فقط

            # الحصول على إحداثيات جميع النقاط
            x_ = [lm.x for lm in hand_landmarks.landmark]
            y_ = [lm.y for lm in hand_landmarks.landmark]
            
            # حساب المسافة المرجعية بين النقطتين 5 و17 (إصبع الخنصر وقاعدة اليد)
            ref_point1 = 5  # طرف الخنصر
            ref_point2 = 17  # قاعدة الخنصر
            ref_distance = math.sqrt((x_[ref_point1] - x_[ref_point2])**2 + 
                            (y_[ref_point1] - y_[ref_point2])**2)
            
            # تطبيع البيانات بالنسبة للمسافة المرجعية
            x_norm = [(x - x_[0]) / ref_distance for x in x_]  # x_[0] هي نقطة قاعدة اليد
            y_norm = [(y - y_[0]) / ref_distance for y in y_]

            data_aux = []
            for i in range(21):  # 21 نقطة لكل يد
                data_aux.append(x_norm[i])
                data_aux.append(y_norm[i])

            if len(data_aux) == 42:
                data.append(data_aux)
                labels.append(dir_)

# حفظ البيانات
f = open('D:\\img\\data.pickle', 'wb')
pickle.dump({'data': data, 'labels': labels}, f)
f.close()