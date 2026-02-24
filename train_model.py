# -*- coding: utf-8 -*-
"""
Model Training Module
وحدة تدريب النموذج
"""
import pickle
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
from config import DATA_PICKLE_PATH, MODEL_PATH, TEST_SIZE

def train_model():
    """Train the sign language recognition model"""
    # Load extracted features
    with open(DATA_PICKLE_PATH, 'rb') as f:
        data_dict = pickle.load(f)
    
    # Filter samples with correct feature length
    filtered_data = [item for item in data_dict['data'] if len(item) == 42]
    filtered_labels = [
        label for i, label in enumerate(data_dict['labels']) 
        if len(data_dict['data'][i]) == 42
    ]
    
    # Convert to numpy arrays
    data = np.asarray(filtered_data)
    labels = np.asarray(filtered_labels)
    
    print(f'Training data shape: {data.shape}')
    print(f'Number of classes: {len(set(labels))}')
    
    # Split data
    x_train, x_test, y_train, y_test = train_test_split(
        data, labels, 
        test_size=TEST_SIZE, 
        shuffle=True, 
        stratify=labels
    )
    
    # Train model
    model = RandomForestClassifier()
    model.fit(x_train, y_train)
    
    # Evaluate
    y_predict = model.predict(x_test)
    score = accuracy_score(y_test, y_predict)
    
    print(f'\nAccuracy: {score * 100:.2f}%')
    print('\nClassification Report:')
    print(classification_report(y_test, y_predict))
    
    # Save model
    with open(MODEL_PATH, 'wb') as f:
        pickle.dump({'model': model}, f)
    
    print(f'\nModel saved to: {MODEL_PATH}')

if __name__ == "__main__":
    train_model()
