"""Standalone preprocessing script — cleans and encodes IBM HR CSV, saves processed splits.

NOTE: The primary ML preprocessing pipeline used during training lives in
src/ml/preprocessing.py. This script can be used independently to generate
processed data artifacts for notebook exploration.
"""

import sys
import os
import pandas as pd
import numpy as np
import joblib
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.model_selection import train_test_split
from imblearn.over_sampling import SMOTE

# Paths
BASE_DIR   = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_CSV    = os.path.join(BASE_DIR, 'data', 'raw', 'HR-Employee-Attrition.csv')
PROC_DIR   = os.path.join(BASE_DIR, 'data', 'processed')
os.makedirs(PROC_DIR, exist_ok=True)

print('=== IBM HR Attrition — Preprocessing ===\n')

# ── 1. Load ────────────────────────────────────────────────────────────────────
df = pd.read_csv(RAW_CSV)
print(f'Loaded: {df.shape[0]} rows, {df.shape[1]} columns')

# ── 2. Drop constants ──────────────────────────────────────────────────────────
DROP_COLS = ['EmployeeCount', 'EmployeeNumber', 'Over18', 'StandardHours']
df.drop(columns=[c for c in DROP_COLS if c in df.columns], inplace=True)
print(f'After dropping constants: {df.shape[1]} columns')

# ── 3. Encode categoricals ─────────────────────────────────────────────────────
label_encoders = {}
cat_cols = df.select_dtypes(include=['object']).columns.tolist()
print(f'Encoding {len(cat_cols)} categorical columns: {cat_cols}')

for col in cat_cols:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    label_encoders[col] = le

# ── 4. Split X / y ─────────────────────────────────────────────────────────────
X = df.drop('Attrition', axis=1)
y = df['Attrition']
feature_names = X.columns.tolist()
print(f'\nClass distribution (0=Stay, 1=Leave):\n{y.value_counts().to_string()}')

# ── 5. Train / test split ──────────────────────────────────────────────────────
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
print(f'\nTrain: {X_train.shape[0]}  Test: {X_test.shape[0]}')

# ── 6. SMOTE ───────────────────────────────────────────────────────────────────
smote = SMOTE(random_state=42)
X_train_res, y_train_res = smote.fit_resample(X_train, y_train)
print(f'After SMOTE — Train: {X_train_res.shape[0]} (balanced)')

# ── 7. Scale ───────────────────────────────────────────────────────────────────
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train_res)
X_test_scaled  = scaler.transform(X_test)
print('Features scaled with StandardScaler.')

# ── 8. Save artifacts ──────────────────────────────────────────────────────────
joblib.dump((X_train_scaled, X_test_scaled, y_train_res, y_test, feature_names),
            os.path.join(PROC_DIR, 'train_test_splits.pkl'))
joblib.dump(scaler,         os.path.join(PROC_DIR, 'scaler.pkl'))
joblib.dump(label_encoders, os.path.join(PROC_DIR, 'label_encoders.pkl'))
df.to_csv(os.path.join(PROC_DIR, 'HR_processed.csv'), index=False)

print(f'\n✅ Saved to data/processed/:')
print('   train_test_splits.pkl')
print('   scaler.pkl')
print('   label_encoders.pkl')
print('   HR_processed.csv')
print('\n Done! Run notebooks/03_model_training.ipynb to train the model.')
