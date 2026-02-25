# System Design
## AI-Based Employee Attrition Prediction & Performance Analytics System

---

## 1. Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                        CLIENT BROWSER                        │
│          HTML + CSS + JavaScript + Chart.js                  │
└─────────────────────┬───────────────────────────────────────┘
                      │ HTTP Requests
┌─────────────────────▼───────────────────────────────────────┐
│                    FLASK BACKEND (Python)                     │
│  ┌──────────┐ ┌──────────┐ ┌───────────┐ ┌──────────────┐  │
│  │ /auth    │ │/dashboard│ │ /predict  │ │  /employees  │  │
│  │ Blueprint│ │ Blueprint│ │ Blueprint │ │  Blueprint   │  │
│  └──────────┘ └──────────┘ └─────┬─────┘ └──────────────┘  │
│                                   │                          │
│  ┌────────────────────────────────▼──────────────────────┐  │
│  │               ML INFERENCE ENGINE                      │  │
│  │   predict.py → load model.pkl → return prediction     │  │
│  └────────────────────────────────────────────────────────┘  │
│                                                               │
│  ┌───────────────────────────────────────────────────────┐  │
│  │        SQLAlchemy ORM  →  MySQL Database              │  │
│  │        User Model       Employee Model                │  │
│  └───────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                    ML TRAINING PIPELINE                       │
│   IBM HR CSV → preprocessing.py → SMOTE → train.py         │
│   LR / RF / XGBoost → best model → models/model.pkl        │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Database ER Diagram

```
┌─────────────────────┐          ┌──────────────────────────┐
│       users         │          │       employees           │
├─────────────────────┤          ├──────────────────────────┤
│ id (PK)             │          │ id (PK)                   │
│ username            │          │ name                      │
│ email (UNIQUE)      │          │ age                       │
│ password (hashed)   │          │ department                │
│ role (user/admin)   │          │ job_role                  │
│ created_at          │          │ monthly_income            │
└─────────────────────┘          │ job_satisfaction (1-4)    │
                                 │ work_life_balance (1-4)   │
                                 │ years_at_company          │
                                 │ overtime (Yes/No)         │
                                 │ attrition (Yes/No)        │
                                 │ performance_rating (1-4)  │
                                 │ created_at                │
                                 └──────────────────────────┘
```

---

## 3. ML Pipeline Design

```
IBM HR CSV (1,470 records, 35 features)
          │
          ▼
    Data Cleaning
    (drop constants: EmployeeCount, Over18, etc.)
          │
          ▼
    Label Encoding
    (categorical → numeric using LabelEncoder)
          │
          ▼
    Train/Test Split
    (80% train, 20% test, stratified)
          │
          ▼
    SMOTE Oversampling
    (balance minority class ~16% → 50%)
          │
          ▼
    StandardScaler
    (normalize all features)
          │
          ├──► Logistic Regression
          ├──► Random Forest (200 trees)
          └──► XGBoost (200 estimators)
                        │
                        ▼
               Compare: F1-Score, ROC-AUC
                        │
                        ▼
               Save best model → models/attrition_model.pkl
```

---

## 4. Use Cases

| Use Case | Actor | Description |
|---|---|---|
| UC-01 | HR Manager | Login to the system |
| UC-02 | HR Manager | View analytics dashboard |
| UC-03 | HR Manager | Predict attrition for an employee |
| UC-04 | HR Manager | Add / view / delete employee records |
| UC-05 | HR Manager | Generate performance report |
| UC-06 | Data Scientist | Train ML model via notebook |
| UC-07 | System Admin | Register a new user account |

---

## 5. Security Design

| Mechanism | Implementation |
|---|---|
| Password hashing | Flask-Bcrypt (salted bcrypt) |
| Session management | Flask-Login with server-side sessions |
| CSRF protection | Flask-WTF CSRF tokens on all forms |
| Secrets management | python-dotenv, never committed to git |
| Access control | `@login_required` on all protected routes |
| SQL injection | SQLAlchemy ORM parameterised queries |
