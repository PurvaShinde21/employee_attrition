"""Prediction module — load trained model and make predictions."""

import os
import joblib
import pandas as pd
import numpy as np


# Load model artifacts (loaded once at module level for performance)
# Resolve MODEL_DIR relative to this file's location so it
# works regardless of the current working directory Flask is launched from.
MODEL_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__)))), 'models')
_model = None
_scaler = None
_encoders = None
_feature_names = None


def _load_artifacts():
    """Lazy-load model artifacts."""
    global _model, _scaler, _encoders, _feature_names

    if _model is None:
        model_path = os.path.join(MODEL_DIR, 'attrition_model.pkl')
        scaler_path = os.path.join(MODEL_DIR, 'scaler.pkl')
        encoders_path = os.path.join(MODEL_DIR, 'encoders.pkl')
        features_path = os.path.join(MODEL_DIR, 'feature_names.pkl')

        if not os.path.exists(model_path):
            raise FileNotFoundError(
                'Trained model not found. Please run src/ml/train.py first.'
            )

        _model = joblib.load(model_path)
        _scaler = joblib.load(scaler_path)
        _encoders = joblib.load(encoders_path)
        _feature_names = joblib.load(features_path)


def predict_attrition(employee_data):
    """Predict attrition risk for an employee.

    Args:
        employee_data: Dictionary of employee features.

    Returns:
        Dictionary with prediction, probability, and risk level.
    """
    _load_artifacts()

    # Create DataFrame from input
    df = pd.DataFrame([employee_data])

    # Encode categorical columns using the saved encoders
    for col, encoder in _encoders.items():
        if col == 'Attrition':
            continue  # Skip the target variable encoder

        if col in df.columns:
            try:
                df[col] = encoder.transform(df[col].astype(str))
            except ValueError:
                # Unseen category — use the most frequent class (index 0)
                df[col] = 0
        else:
            # Feature not provided — use the most frequent encoded value
            df[col] = 0

    # Ensure all features are present and in correct order
    for col in _feature_names:
        if col not in df.columns:
            df[col] = 0

    df = df[_feature_names]

    # Scale and predict
    X_scaled = _scaler.transform(df)
    prediction = _model.predict(X_scaled)[0]
    probability = _model.predict_proba(X_scaled)[0]

    attrition_prob = round(float(probability[1]) * 100, 2)

    # Determine risk level
    if attrition_prob >= 70:
        risk_level = 'High'
    elif attrition_prob >= 40:
        risk_level = 'Medium'
    else:
        risk_level = 'Low'

    return {
        'prediction': 'Yes' if prediction == 1 else 'No',
        'probability': attrition_prob,
        'risk_level': risk_level,
        'details': {
            'stay_probability': round(float(probability[0]) * 100, 2),
            'leave_probability': attrition_prob
        }
    }
