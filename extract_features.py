# -*- coding: utf-8 -*-
"""
Feature Extraction Module
وحدة استخراج معالم اليد
"""
import os
import cv2
import mediapipe as mp
import pickle
import numpy as np
import math
from config import DATA_DIR, DATA_PICKLE_PATH, MIN_DETECTION_CONFIDENCE

# Initialize MediaPipe
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=True, 
    max_num_hands=1, 
    min_detection_confidence=MIN_DETECTION_CONFIDENCE
)

def extract_features():
    """Extract hand landmarks from collected images"""
    data = []
    labels = []
    
    for dir_ in os.listdir(DATA_DIR):
        class_path = os.path.join(DATA_DIR, dir_)
        if not os.path.isdir(class_path):
            continue
        
        print(f'Processing class: {dir_}')
        
        for img_path in os.listdir(class_path):
            full_img_path = os.path.join(class_path, img_path)
            img = cv2.imread(full_img_path)
            if img is None:
                continue
            
            img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
            results = hands.process(img_rgb)
            
            if results.multi_hand_landmarks:
                hand_landmarks = results.multi_hand_landmarks[0]
                
                # Get all landmark coordinates
                x_ = [lm.x for lm in hand_landmarks.landmark]
                y_ = [lm.y for lm in hand_landmarks.landmark]
                
                # Calculate reference distance between points 5 and 17
                ref_point1, ref_point2 = 5, 17
                ref_distance = math.sqrt(
                    (x_[ref_point1] - x_[ref_point2])**2 + 
                    (y_[ref_point1] - y_[ref_point2])**2
                )
                
                # Normalize data relative to reference distance
                x_norm = [(x - x_[0]) / ref_distance for x in x_]
                y_norm = [(y - y_[0]) / ref_distance for y in y_]
                
                # Create feature vector (21 points x 2 coordinates = 42)
                data_aux = []
                for i in range(21):
                    data_aux.append(x_norm[i])
                    data_aux.append(y_norm[i])
                
                if len(data_aux) == 42:
                    data.append(data_aux)
                    labels.append(dir_)
    
    # Save extracted features
    with open(DATA_PICKLE_PATH, 'wb') as f:
        pickle.dump({'data': data, 'labels': labels}, f)
    
    print(f'Extracted {len(data)} samples')
    print(f'Saved to: {DATA_PICKLE_PATH}')

if __name__ == "__main__":
    extract_features()
