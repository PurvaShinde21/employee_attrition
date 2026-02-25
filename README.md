#  AI-Based Employee Attrition Prediction & Performance Analytics

An AI-powered system that predicts employee attrition and analyzes performance using machine learning. Helps HR departments make data-driven decisions, reduce turnover, and automate employee data analysis.

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-3.1-green?logo=flask)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.6-orange?logo=scikit-learn)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

##  Features

- **Attrition Prediction** — Predict whether an employee is likely to leave using ML models
- **Performance Analytics** — Dashboard with charts and insights on workforce data
- **Model Comparison** — Logistic Regression, Random Forest, and XGBoost
- **Interactive Dashboard** — Real-time analytics with Chart.js
- **Employee Management** — CRUD operations for employee records
- **Report Generation** — Export analytical reports
- **Secure Authentication** — Login/register with hashed passwords

---

##  Tech Stack

| Layer | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript, Chart.js |
| Backend | Python, Flask |
| ML/AI | Scikit-learn, XGBoost, Pandas, NumPy |
| Database | MySQL / SQLAlchemy |
| Visualization | Matplotlib, Seaborn, Chart.js |

---

##  Project Structure

```
├── config/              # App configuration
├── data/                # Raw & processed datasets
├── docs/                # Documentation & diagrams
├── models/              # Trained ML models (.pkl)
├── notebooks/           # Jupyter notebooks (EDA, training)
├── scripts/             # DB setup & seed scripts
├── src/                 # Flask application source
│   ├── routes/          # API & page routes
│   ├── models/          # Database models
│   ├── ml/              # ML pipeline (train, predict)
│   └── utils/           # Helper functions
├── static/              # CSS, JS, images
├── templates/           # Jinja2 HTML templates
└── tests/               # Unit & integration tests
```

---

## ⚙️ Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/your-username/employee-attrition-prediction.git
cd employee-attrition-prediction
```

### 2. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate    # Linux/Mac
venv\Scripts\activate       # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment
```bash
cp .env.example .env
# Edit .env with your database credentials and secret key
```

### 5. Initialize database
```bash
python scripts/setup_db.py
python scripts/seed_data.py   # Optional: load sample data
```

### 6. Run the application
```bash
flask run
```
Open `http://127.0.0.1:5000` in your browser.

---

##  Running Tests
```bash
pytest tests/ -v --cov=src
```

---

## ML Models Used

| Model | Purpose |
|---|---|
| Logistic Regression | Baseline, interpretable |
| Random Forest | Non-linear relationships, feature importance |
| XGBoost | Best accuracy on tabular data |

**Dataset:** IBM HR Analytics Employee Attrition & Performance (Kaggle)

---

## Deployment

### Vercel
1. Install Vercel CLI: `npm i -g vercel`
2. Run `vercel` and follow prompts.
3. Configure environment variables (`SQLALCHEMY_DATABASE_URI`, `SECRET_KEY`) in Vercel dashboard.

### Render
1. Connect your GitHub repository to Render.
2. Create a new **Web Service**.
3. Render will automatically detect the `render.yaml` blueprint.
4. Configure environment variables in the Render dashboard.

## License

This project is licensed under the MIT License — see [LICENSE](LICENSE) for details.
