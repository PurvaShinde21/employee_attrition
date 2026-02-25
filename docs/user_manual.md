# User Manual
## AI-Based Employee Attrition Prediction & Performance Analytics System

---

## Getting Started

### 1. Access the Application
Open your browser and go to: `http://127.0.0.1:5000`

### 2. Create an Account
- Click **"Create one"** on the login page
- Enter your Full Name, Email, and Password
- Click **"Create Account"**

> 💡 A default admin account is seeded at `admin@attritionai.com / admin123`

### 3. Login
- Enter your registered email and password
- Click **"Sign In"**

---

## Dashboard

The dashboard shows four key metrics at the top:
- **Total Employees** — all records in the system
- **Active Employees** — employees who are still employed
- **Attrition Count** — employees who have left
- **Attrition Rate** — percentage of employees who left

Below the stats, three charts are displayed:
- **Department-wise Attrition** (bar chart)
- **Active vs Left** distribution (doughnut chart)
- **Job Satisfaction** distribution (polar area chart)

---

## Predict Attrition

1. Click **"Predict Attrition"** in the sidebar
2. Fill in all 16 employee detail fields (Age, Monthly Income, Overtime, etc.)
3. Click **"Predict Attrition Risk"**
4. The system displays:
   - Risk Level: **Low / Medium / High**
   - Probability of leaving (0–100%)
   - Probability of staying

| Risk Level | Probability | Recommended Action |
|---|---|---|
| 🟢 Low | < 40% | Monitor regularly |
| 🟡 Medium | 40–69% | Engagement strategy |
| 🔴 High | ≥ 70% | Immediate intervention |

---

## Employee Management

### View Employees
- Click **"Employees"** in the sidebar
- Use the search bar to filter by Name, Department, or Job Role
- Each row shows: ID, Name, Age, Department, Job Role, Monthly Income, Satisfaction, Status

### Add an Employee
- Click **"➕ Add Employee"**
- Fill in the required fields and click **"✅ Add Employee"**

### Delete an Employee
- Click the **"Delete"** button on any employee row
- Confirm the popup dialog

---

## Reports

Click **"Reports"** in the sidebar to access:
1. **Attrition Summary Report** — overall metrics and trends
2. **Employee Performance Report** — satisfaction and rating analysis
3. **ML Model Accuracy Report** — model comparison and metrics

---

## Training the ML Model

> This is a one-time setup step done by the data scientist/admin.

1. Download the IBM HR dataset from Kaggle and place it at `data/raw/HR-Employee-Attrition.csv`
2. Install dependencies: `pip install -r requirements.txt`
3. Open and run notebooks in order:
   - `notebooks/01_eda.ipynb`
   - `notebooks/02_feature_engineering.ipynb`
   - `notebooks/03_model_training.ipynb`
   - `notebooks/04_model_evaluation.ipynb`
4. The trained model is saved to `models/attrition_model.pkl` automatically
