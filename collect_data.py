# -*- coding: utf-8 -*-
"""
Data Collection Module
وحدة جمع بيانات التدريب
"""
import os
import cv2
import mediapipe as mp
import sys
from config import DATA_DIR, NUMBER_OF_CLASSES, DATASET_SIZE

# Disable TensorFlow messages
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'
sys.stdout.reconfigure(encoding='utf-8')

# Initialize MediaPipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=False, 
    min_detection_confidence=0.7
)

def collect_data():
    """Collect training data from webcam"""
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Error: Cannot open camera.")
        return
    
    for class_name in range(NUMBER_OF_CLASSES):
        class_dir = os.path.join(DATA_DIR, str(class_name))
        os.makedirs(class_dir, exist_ok=True)
        
        print(f'Collecting data for class {class_name}')
        print('Press "Q" when ready...')
        
        while True:
            ret, frame = cap.read()
            frame = cv2.flip(frame, 1)
            if not ret:
                continue
            
            cv2.putText(frame, f'Class {class_name} - Ready? Press "Q"', 
                       (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            cv2.imshow('frame', frame)
            
            if cv2.waitKey(1) == ord('q'):
                break
        
        counter = 0
        while counter < DATASET_SIZE:
            ret, frame = cap.read()
            frame = cv2.flip(frame, 1)
            if not ret:
                continue
            
            # Save image
            img_path = os.path.join(class_dir, f'{counter}.jpg')
            cv2.imwrite(img_path, frame)
            print(f'Saved image {counter} for class {class_name}')
            counter += 1
            
            cv2.putText(frame, f'Capturing: {counter}/{DATASET_SIZE}', 
                       (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            cv2.imshow('frame', frame)
            cv2.waitKey(1)
    
    cap.release()
    cv2.destroyAllWindows()
    print('Data collection complete!')

if __name__ == "__main__":
    collect_data()
