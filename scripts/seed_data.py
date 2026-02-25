"""Seed database from full IBM HR Analytics CSV dataset."""

import sys
import os
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.app import create_app, db, bcrypt
from src.models.user import User
from src.models.employee import Employee

CSV_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                        'data', 'raw', 'HR-Employee-Attrition.csv')

app = create_app()

with app.app_context():
    # ── 1. Admin user ────────────────────────────────────────────────────────
    admin = User.query.filter_by(email='admin@attritionai.com').first()
    if not admin:
        hashed_pw = bcrypt.generate_password_hash('admin123').decode('utf-8')
        admin = User(username='Admin', email='admin@attritionai.com',
                     password=hashed_pw, role='admin')
        db.session.add(admin)
        print('✅ Admin user created (admin@attritionai.com / admin123)')
    else:
        print('[INFO]️  Admin user already exists')

    # ── 2. Import full IBM HR CSV ─────────────────────────────────────────────
    if Employee.query.count() > 0:
        confirm = input(f'\n⚠️  {Employee.query.count()} employees already exist.\n'
                        'Delete all and re-import from CSV? (yes/no): ').strip().lower()
        if confirm == 'yes':
            Employee.query.delete()
            db.session.commit()
            print('🗑️  Existing records cleared.')
        else:
            print('[INFO]️  Skipping employee import.')
            db.session.commit()
            sys.exit(0)

    if not os.path.exists(CSV_PATH):
        print(f'❌ CSV not found at: {CSV_PATH}')
        print('   Please place HR-Employee-Attrition.csv in data/raw/')
        sys.exit(1)

    df = pd.read_csv(CSV_PATH)
    print(f'\n📄 Loaded CSV: {len(df)} rows, {len(df.columns)} columns')

    # Build a synthetic name from EmployeeNumber (dataset has no names)
    first_names = ['James', 'Mary', 'John', 'Patricia', 'Robert', 'Jennifer',
                   'Michael', 'Linda', 'William', 'Barbara', 'David', 'Susan',
                   'Richard', 'Jessica', 'Joseph', 'Sarah', 'Thomas', 'Karen',
                   'Charles', 'Lisa', 'Christopher', 'Nancy', 'Daniel', 'Betty',
                   'Matthew', 'Margaret', 'Anthony', 'Sandra', 'Donald', 'Ashley']
    last_names  = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia',
                   'Miller', 'Davis', 'Rodriguez', 'Martinez', 'Hernandez',
                   'Lopez', 'Gonzalez', 'Wilson', 'Anderson', 'Thomas', 'Taylor',
                   'Moore', 'Jackson', 'Martin', 'Lee', 'Perez', 'Thompson',
                   'White', 'Harris', 'Sanchez', 'Clark', 'Ramirez', 'Lewis', 'Robinson']

    employees = []
    for i, row in df.iterrows():
        emp_num = int(row.get('EmployeeNumber', i + 1))
        name = f"{first_names[emp_num % len(first_names)]} {last_names[(emp_num // len(first_names)) % len(last_names)]}"

        emp = Employee(
            name=name,
            age=int(row.get('Age', 0)),
            attrition=str(row.get('Attrition', 'No')),
            department=str(row.get('Department', '')),
            job_role=str(row.get('JobRole', '')),
            job_level=int(row.get('JobLevel', 1)),
            monthly_income=int(row.get('MonthlyIncome', 0)),
            daily_rate=int(row.get('DailyRate', 0)),
            distance_from_home=int(row.get('DistanceFromHome', 0)),
            environment_satisfaction=int(row.get('EnvironmentSatisfaction', 1)),
            job_satisfaction=int(row.get('JobSatisfaction', 1)),
            job_involvement=int(row.get('JobInvolvement', 1)),
            work_life_balance=int(row.get('WorkLifeBalance', 1)),
            overtime=str(row.get('OverTime', 'No')),
            num_companies_worked=int(row.get('NumCompaniesWorked', 0)),
            total_working_years=int(row.get('TotalWorkingYears', 0)),
            years_at_company=int(row.get('YearsAtCompany', 0)),
            years_in_current_role=int(row.get('YearsInCurrentRole', 0)),
            years_since_last_promotion=int(row.get('YearsSinceLastPromotion', 0)),
            years_with_curr_manager=int(row.get('YearsWithCurrManager', 0)),
            performance_rating=int(row.get('PerformanceRating', 3)),
        )
        employees.append(emp)

        if (i + 1) % 100 == 0:
            print(f'  Processed {i + 1}/{len(df)} rows...', end='\r')

    db.session.bulk_save_objects(employees)
    db.session.commit()
    print(f'\n✅ {len(employees)} employees imported from CSV!')
    print('✅ Database seeded successfully!')
