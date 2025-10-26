"""
Flight Delay Prediction - Sample Usage Script

This script demonstrates how to load and use the trained models
for making predictions on new flight data.

Author: Flight Delay Prediction Project
Date: October 2025
"""

import joblib
import pandas as pd
import numpy as np
from datetime import datetime

def load_models():
    """Load all trained models and preprocessing objects"""
    print("Loading trained models and preprocessing objects...")
    
    models = {
        'logistic_regression': joblib.load('model_logistic.pkl'),
        'random_forest': joblib.load('model_random_forest.pkl'),
        'scaler': joblib.load('scaler.pkl'),
        'label_encoders': joblib.load('label_encoders.pkl'),
        'feature_names': joblib.load('feature_names.pkl')
    }
    
    print("✓ All models loaded successfully!")
    return models

def preprocess_new_data(flight_data, models):
    """
    Preprocess new flight data for prediction
    
    Parameters:
    -----------
    flight_data : dict
        Dictionary containing flight information
        Example: {
            'FlightDate': '2024-01-15',
            'Airline': 'AA',
            'Origin': 'JFK',
            'Dest': 'LAX',
            'DepTime': 1430,
            'Distance': 2475,
            'WeatherDelay': 0,
            'CarrierDelay': 0,
            'DepDelay': 5
        }
    models : dict
        Dictionary containing loaded models and preprocessing objects
    
    Returns:
    --------
    pandas.DataFrame : Preprocessed data ready for prediction
    """
    
    # Create DataFrame from input
    df = pd.DataFrame([flight_data])
    
    # Convert FlightDate to datetime and extract features
    if 'FlightDate' in df.columns:
        df['FlightDate'] = pd.to_datetime(df['FlightDate'])
        df['Weekday'] = df['FlightDate'].dt.dayofweek
        df['Month'] = df['FlightDate'].dt.month
        df['DayOfMonth'] = df['FlightDate'].dt.day
        df['Quarter'] = df['FlightDate'].dt.quarter
        df = df.drop('FlightDate', axis=1)
    
    # Encode categorical features
    label_encoders = models['label_encoders']
    for col in ['Airline', 'Origin', 'Dest']:
        if col in df.columns:
            le = label_encoders[col]
            # Handle unseen categories
            df[col] = df[col].map(lambda x: x if x in le.classes_ else le.classes_[0])
            df[col + '_Encoded'] = le.transform(df[col])
            df = df.drop(col, axis=1)
    
    # Ensure all required features are present
    feature_names = models['feature_names']
    for feature in feature_names:
        if feature not in df.columns:
            df[feature] = 0
    
    # Select and order features
    df = df[feature_names]
    
    return df

def predict_delay(flight_data, model_type='random_forest'):
    """
    Predict if a flight will be delayed
    
    Parameters:
    -----------
    flight_data : dict
        Flight information
    model_type : str
        'logistic_regression' or 'random_forest'
    
    Returns:
    --------
    dict : Prediction results with probability
    """
    
    # Load models
    models = load_models()
    
    # Preprocess data
    processed_data = preprocess_new_data(flight_data, models)
    
    # Select model
    if model_type == 'logistic_regression':
        model = models['logistic_regression']
        scaler = models['scaler']
        processed_data = scaler.transform(processed_data)
    else:
        model = models['random_forest']
    
    # Make prediction
    prediction = model.predict(processed_data)[0]
    probability = model.predict_proba(processed_data)[0]
    
    # Format results
    result = {
        'prediction': 'Delayed' if prediction == 1 else 'On-time',
        'delay_probability': f"{probability[1]*100:.2f}%",
        'on_time_probability': f"{probability[0]*100:.2f}%",
        'model_used': model_type
    }
    
    return result

def main():
    """Main function - Example usage"""
    
    print("="*60)
    print("FLIGHT DELAY PREDICTION - SAMPLE USAGE")
    print("="*60)
    print()
    
    # Example 1: Morning flight from JFK to LAX
    print("Example 1: Morning Domestic Flight")
    print("-" * 60)
    
    flight_1 = {
        'FlightDate': '2024-06-15',
        'Airline': 'AA',
        'Origin': 'JFK',
        'Dest': 'LAX',
        'DepTime': 800,
        'ArrTime': 1130,
        'Distance': 2475,
        'WeatherDelay': 0,
        'CarrierDelay': 0,
        'DepDelay': 5
    }
    
    print("Flight Details:")
    for key, value in flight_1.items():
        print(f"  {key}: {value}")
    
    print("\nPredictions:")
    
    # Predict using Random Forest
    result_rf = predict_delay(flight_1, model_type='random_forest')
    print(f"\n  Random Forest Model:")
    print(f"    Prediction: {result_rf['prediction']}")
    print(f"    Delay Probability: {result_rf['delay_probability']}")
    print(f"    On-time Probability: {result_rf['on_time_probability']}")
    
    # Predict using Logistic Regression
    result_lr = predict_delay(flight_1, model_type='logistic_regression')
    print(f"\n  Logistic Regression Model:")
    print(f"    Prediction: {result_lr['prediction']}")
    print(f"    Delay Probability: {result_lr['delay_probability']}")
    print(f"    On-time Probability: {result_lr['on_time_probability']}")
    
    print("\n" + "="*60)
    
    # Example 2: Flight with weather delay
    print("\nExample 2: Flight with Weather Delay")
    print("-" * 60)
    
    flight_2 = {
        'FlightDate': '2024-12-20',
        'Airline': 'DL',
        'Origin': 'ORD',
        'Dest': 'MIA',
        'DepTime': 1500,
        'ArrTime': 1930,
        'Distance': 1200,
        'WeatherDelay': 30,
        'CarrierDelay': 10,
        'DepDelay': 40
    }
    
    print("Flight Details:")
    for key, value in flight_2.items():
        print(f"  {key}: {value}")
    
    print("\nPredictions:")
    
    result_rf2 = predict_delay(flight_2, model_type='random_forest')
    print(f"\n  Random Forest Model:")
    print(f"    Prediction: {result_rf2['prediction']}")
    print(f"    Delay Probability: {result_rf2['delay_probability']}")
    print(f"    On-time Probability: {result_rf2['on_time_probability']}")
    
    print("\n" + "="*60)
    print("\n✓ Prediction examples completed successfully!")
    print("\nNote: Update the flight_data dictionary with your own values")
    print("      to predict delays for specific flights.")
    print("="*60)

if __name__ == "__main__":
    try:
        main()
    except FileNotFoundError as e:
        print("\n❌ Error: Model files not found!")
        print("Please run the Jupyter notebook first to train and save the models.")
        print(f"\nDetails: {e}")
    except Exception as e:
        print(f"\n❌ An error occurred: {e}")
        print("\nPlease ensure:")
        print("1. All model files (.pkl) are in the current directory")
        print("2. Required libraries are installed (pip install -r requirements.txt)")
        print("3. Flight data dictionary contains all required fields")
