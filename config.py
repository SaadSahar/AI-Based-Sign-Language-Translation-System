# -*- coding: utf-8 -*-
"""
Configuration Settings
إعدادات نظام ترجمة لغة الإشارة
"""
import os
from pathlib import Path

# ===================== Project Paths =====================
BASE_DIR = Path(__file__).parent.absolute()

# Data directories
DATA_DIR = str(BASE_DIR / "data")
MODELS_DIR = str(BASE_DIR / "data" / "models")
SIGN_IMAGES_DIR = str(BASE_DIR / "data" / "sign_images")

# Model file
MODEL_PATH = str(BASE_DIR / "data" / "models" / "model.p")
DATA_PICKLE_PATH = str(BASE_DIR / "data" / "models" / "data.pickle")

# ===================== Training Settings =====================
NUMBER_OF_CLASSES = 3
DATASET_SIZE = 300
TEST_SIZE = 0.2

# ===================== MediaPipe Settings =====================
MIN_DETECTION_CONFIDENCE = 0.3
MIN_TRACKING_CONFIDENCE = 0.5
MAX_NUM_HANDS = 1

# ===================== Recognition Settings =====================
# Label mapping
LABELS_DICT = {
    0: 'hi',
    1: 'come', 
    2: 'stop'
}

# Sign language images directory (for speech-to-sign)
SIGN_IMAGES_BASE_DIR = str(BASE_DIR / "data" / "sign_images")

# ===================== Create directories =====================
for dir_path in [DATA_DIR, MODELS_DIR, SIGN_IMAGES_DIR]:
    os.makedirs(dir_path, exist_ok=True)
