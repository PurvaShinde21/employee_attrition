import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

import joblib
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score,
    f1_score, roc_auc_score, classification_report, confusion_matrix
)
from imblearn.over_sampling import SMOTE
from src.ml.preprocessing import prepare_dataset, scale_features


def train_models(data_path='data/raw/HR-Employee-Attrition.csv'):
    """Train and compare multiple ML models.

    Args:
        data_path: Path to the raw dataset CSV.

    Returns:
        Dictionary with model results and metrics.
    """
    # Prepare data
    X, y, encoders = prepare_dataset(data_path)
    print(f"Data loaded: X shape={X.shape}, y shape={y.shape}")
    print(f"Target distribution: {y.value_counts().to_dict()}")

    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    # Handle class imbalance with SMOTE
    smote = SMOTE(random_state=42)
    X_train_resampled, y_train_resampled = smote.fit_resample(X_train, y_train)
    print(f"SMOTE complete: X_train_resampled shape={X_train_resampled.shape}")

    # Scale features
    X_train_scaled, X_test_scaled, scaler = scale_features(
        X_train_resampled, X_test
    )

    # Define models
    models = {
        'Logistic Regression': LogisticRegression(max_iter=1000, random_state=42),
        'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42),
        'XGBoost': XGBClassifier(
            n_estimators=100, max_depth=5,
            learning_rate=0.1, random_state=42,
            eval_metric='logloss'
        )
    }

    results = {}
    best_model = None
    best_f1 = 0

    for name, model in models.items():
        print(f'\nTraining {name}...')
        model.fit(X_train_scaled, y_train_resampled)
        y_pred = model.predict(X_test_scaled)
        y_prob = model.predict_proba(X_test_scaled)[:, 1]

        metrics = {
            'accuracy': round(accuracy_score(y_test, y_pred), 4),
            'precision': round(precision_score(y_test, y_pred), 4),
            'recall': round(recall_score(y_test, y_pred), 4),
            'f1_score': round(f1_score(y_test, y_pred), 4),
            'roc_auc': round(roc_auc_score(y_test, y_prob), 4),
            'confusion_matrix': confusion_matrix(y_test, y_pred).tolist(),
            'classification_report': classification_report(y_test, y_pred),
        }

        results[name] = metrics
        print(f'{name} — F1: {metrics["f1_score"]}, AUC: {metrics["roc_auc"]}')

        if metrics['f1_score'] > best_f1:
            best_f1 = metrics['f1_score']
            best_model = model
            best_name = name

    print(f"\nFinal Selection: {best_name} (F1={best_f1})")

    # Save best model, scaler, and encoders
    os.makedirs('models', exist_ok=True)
    if best_model is not None:
        print(f"Saving best model: {type(best_model).__name__}")
        joblib.dump(best_model, 'models/attrition_model.pkl')
    else:
        print("❌ Error: No best model found! Check training logic.")
    joblib.dump(scaler, 'models/scaler.pkl')
    joblib.dump(encoders, 'models/encoders.pkl')
    joblib.dump(X.columns.tolist(), 'models/feature_names.pkl')

    print(f'\nBest model saved! F1 Score: {best_f1}')
    return results


if __name__ == '__main__':
    results = train_models()
    
    print('\n' + '='*50)
    print('         FINAL MODEL COMPARISON')
    print('='*50)
    
    for name, metrics in results.items():
        print(f'\n--- {name} ---')
        print(f"Accuracy:  {metrics['accuracy']:.4f}")
        print(f"F1 Score:  {metrics['f1_score']:.4f}")
        print(f"ROC-AUC:   {metrics['roc_auc']:.4f}")
        print("\nClassification Report:")
        print(metrics['classification_report'])
        
    print('\n' + '='*50)
    print('DONE: Training Complete. Best model saved to models/attrition_model.pkl')
    print('='*50)
