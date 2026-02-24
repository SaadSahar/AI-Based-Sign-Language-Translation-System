# -*- coding: utf-8 -*-
"""
Real-time Sign Recognition Module
وحدة التعرف على الإشارات بالوقت الفعلي
"""
import pickle
import cv2
import mediapipe as mp
import numpy as np
import math
from config import MODEL_PATH, LABELS_DICT, MIN_DETECTION_CONFIDENCE

# Load trained model
with open(MODEL_PATH, 'rb') as f:
    model_dict = pickle.load(f)
model = model_dict['model']

# Initialize MediaPipe
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
mp_drawing_styles = mp.solutions.drawing_styles

hands = mp_hands.Hands(
    static_image_mode=True, 
    min_detection_confidence=MIN_DETECTION_CONFIDENCE
)

def recognize_signs():
    """Real-time sign language recognition from webcam"""
    cap = cv2.VideoCapture(0)
    
    print("Starting sign recognition...")
    print("Press 'q' to quit")
    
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
                # Draw landmarks
                mp_drawing.draw_landmarks(
                    frame,
                    hand_landmarks,
                    mp_hands.HAND_CONNECTIONS,
                    mp_drawing_styles.get_default_hand_landmarks_style(),
                    mp_drawing_styles.get_default_hand_connections_style()
                )
                
                # Collect landmark coordinates
                for i in range(len(hand_landmarks.landmark)):
                    x = hand_landmarks.landmark[i].x
                    y = hand_landmarks.landmark[i].y
                    x_.append(x)
                    y_.append(y)
                
                # Calculate reference distance
                ref_distance = math.sqrt(
                    (x_[5] - x_[17])**2 + (y_[5] - y_[17])**2
                )
                
                # Normalize coordinates
                for i in range(len(hand_landmarks.landmark)):
                    x = (hand_landmarks.landmark[i].x - x_[0]) / ref_distance
                    y = (hand_landmarks.landmark[i].y - y_[0]) / ref_distance
                    data_aux.append(x)
                    data_aux.append(y)
            
            # Predict sign
            if len(data_aux) == 42:
                prediction = model.predict([np.asarray(data_aux)])
                predicted_sign = LABELS_DICT.get(int(prediction[0]), 'Unknown')
                
                # Display result
                cv2.putText(
                    frame, predicted_sign, (50, 100),
                    cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 255), 3
                )
        
        cv2.imshow('Sign Language Recognition', frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    recognize_signs()
