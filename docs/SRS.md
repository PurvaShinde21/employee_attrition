# Software Requirements Specification (SRS)
## AI-Based Employee Attrition Prediction & Performance Analytics System

**Version:** 1.0  
**Date:** February 2026

---

## 1. Introduction

### 1.1 Purpose
This SRS document describes the functional and non-functional requirements for the AI-Based Employee Attrition Prediction and Performance Analytics System.

### 1.2 Scope
The system predicts employee attrition using machine learning and provides HR departments with an analytics dashboard, employee management tools, and automated report generation.

### 1.3 Definitions
| Term | Definition |
|---|---|
| Attrition | Voluntary or involuntary departure of an employee |
| ML | Machine Learning |
| SMOTE | Synthetic Minority Oversampling Technique |
| ROC-AUC | Receiver Operating Characteristic — Area Under Curve |
| HR | Human Resources |

---

## 2. System Overview

The system consists of:
1. **Frontend** — Web dashboard (HTML, CSS, JavaScript, Chart.js)
2. **Backend** — Flask REST API with SQLAlchemy ORM
3. **ML Pipeline** — Scikit-learn + XGBoost attrition prediction model
4. **Database** — MySQL storing user and employee records

---

## 3. Functional Requirements

### FR-01: User Authentication
- The system SHALL allow users to register with username, email, and password
- The system SHALL authenticate users via email/password login
- Passwords SHALL be hashed using bcrypt
- The system SHALL support session management via Flask-Login

### FR-02: Employee Management
- The system SHALL allow authorised users to add employee records
- The system SHALL list all employees with search and pagination
- The system SHALL allow deletion of employee records
- Each employee record SHALL include: Name, Age, Department, Job Role, Monthly Income, Job Satisfaction, Years at Company, Attrition Status

### FR-03: Attrition Prediction
- The system SHALL accept 16 employee feature inputs
- The system SHALL predict whether an employee will leave (Yes/No)
- The system SHALL return attrition probability (0–100%)
- The system SHALL classify risk as Low / Medium / High
- The system SHALL expose a REST API endpoint (`POST /api/predict`)

### FR-04: Analytics Dashboard
- The system SHALL display total employees, active employees, attrition count, and attrition rate
- The system SHALL render a department-wise attrition bar chart
- The system SHALL render an attrition distribution doughnut chart
- The system SHALL render a job satisfaction polar area chart

### FR-05: Report Generation
- The system SHALL provide an Attrition Summary Report
- The system SHALL provide an Employee Performance Report
- The system SHALL provide an ML Model Accuracy Report

---

## 4. Non-Functional Requirements

| ID | Requirement | Target |
|---|---|---|
| NFR-01 | Performance | Page load < 3 seconds |
| NFR-02 | Prediction latency | < 500ms per API call |
| NFR-03 | Security | CSRF protection on all forms |
| NFR-04 | Security | All secrets via environment variables |
| NFR-05 | Usability | Responsive design (mobile + desktop) |
| NFR-06 | Reliability | The app SHALL handle invalid inputs gracefully |
| NFR-07 | ML Accuracy | Model F1-Score ≥ 70%, ROC-AUC ≥ 80% |

---

## 5. System Constraints
- Python 3.10+
- MySQL 8.0+ or compatible
- Requires IBM HR Analytics dataset (1,470 records)
- Model must be trained before prediction endpoint is available
