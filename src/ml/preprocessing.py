"""Data preprocessing and feature engineering for ML pipeline."""

import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder, StandardScaler


def load_and_clean_data(filepath):
    """Load CSV dataset and perform initial cleaning.

    Args:
        filepath: Path to the raw CSV file.

    Returns:
        Cleaned pandas DataFrame.
    """
    df = pd.read_csv(filepath)

    # Drop columns with no predictive value
    drop_cols = ['EmployeeCount', 'EmployeeNumber', 'Over18', 'StandardHours']
    df.drop(columns=[c for c in drop_cols if c in df.columns], inplace=True)

    # Handle missing values
    df.fillna(df.median(numeric_only=True), inplace=True)

    return df


def encode_features(df):
    """Encode categorical features using Label Encoding.

    Args:
        df: Cleaned DataFrame.

    Returns:
        Tuple of (encoded DataFrame, dict of LabelEncoders).
    """
    encoders = {}
    categorical_cols = df.select_dtypes(include=['object']).columns

    for col in categorical_cols:
        le = LabelEncoder()
        df[col] = le.fit_transform(df[col].astype(str))
        encoders[col] = le

    return df, encoders


def scale_features(X_train, X_test):
    """Standardize numerical features.

    Args:
        X_train: Training features.
        X_test: Testing features.

    Returns:
        Tuple of (scaled X_train, scaled X_test, fitted scaler).
    """
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    return X_train_scaled, X_test_scaled, scaler


def prepare_dataset(filepath):
    """Full preprocessing pipeline: load, clean, encode, split.

    Args:
        filepath: Path to raw CSV.

    Returns:
        Tuple of (X, y, encoders).
    """
    df = load_and_clean_data(filepath)
    df, encoders = encode_features(df)

    # Target variable
    y = df['Attrition']
    X = df.drop('Attrition', axis=1)

    return X, y, encoders
