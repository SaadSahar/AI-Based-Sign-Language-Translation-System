import pickle
import cv2
import mediapipe as mp
import numpy as np
import math

# تحميل النموذج المدرب
model_dict = pickle.load(open('D:\\img\\model.p', 'rb'))
model = model_dict['model']

# بدء كاميرا الويب
cap = cv2.VideoCapture(0)

# إعداد MediaPipe
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
mp_drawing_styles = mp.solutions.drawing_styles

hands = mp_hands.Hands(static_image_mode=True, min_detection_confidence=0.3)

# قاموس التسميات
labels_dict = {0: 'hi', 1: 'come', 2: 'stop'}

while True:
    data_aux = []
    x_ = []
    y_ = []

    ret, frame = cap.read()
    frame = cv2.flip(frame, 1)
    
    if not ret:
        break
    
    H, W, _ = frame.shape
    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = hands.process(frame_rgb)
    
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            # رسم معالم اليد
            mp_drawing.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS,
                mp_drawing_styles.get_default_hand_landmarks_style(),
                mp_drawing_styles.get_default_hand_connections_style())

            # جمع إحداثيات النقاط
            for i in range(len(hand_landmarks.landmark)):
                x = hand_landmarks.landmark[i].x
                y = hand_landmarks.landmark[i].y
                x_.append(x)
                y_.append(y)

            # حساب المسافة المرجعية بين النقطتين 5 و17 (إصبع الخنصر وقاعدة اليد)
            ref_point1 = 5  # طرف الخنصر
            ref_point2 = 17  # قاعدة الخنصر
            ref_distance = math.sqrt((x_[ref_point1] - x_[ref_point2])**2 + 
                                   (y_[ref_point1] - y_[ref_point2])**2)

            # تطبيع البيانات بالنسبة للمسافة المرجعية
            for i in range(len(hand_landmarks.landmark)):
                x = (hand_landmarks.landmark[i].x - x_[0]) / ref_distance  # x_[0] هي نقطة قاعدة اليد
                y = (hand_landmarks.landmark[i].y - y_[0]) / ref_distance
                data_aux.append(x)
                data_aux.append(y)

        # التنبؤ بالإشارة
        if len(data_aux) == 42:  # تأكد من أن لديك 42 قيمة (21 نقطة × 2 إحداثيات)
            prediction = model.predict([np.asarray(data_aux)])
            predicted_character = labels_dict[int(prediction[0])]
            
            # عرض النتيجة على الشاشة
            cv2.putText(frame, predicted_character, (100, 100), 
                        cv2.FONT_HERSHEY_SIMPLEX, 1.3, (0, 0, 255), 3, cv2.LINE_AA)

    cv2.imshow('frame', frame)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()