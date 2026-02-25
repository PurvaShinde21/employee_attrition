"""Employee database model."""

from src.app import db
from datetime import datetime, timezone


class Employee(db.Model):
    """Employee model matching IBM HR Analytics dataset fields."""

    __tablename__ = 'employees'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer)
    attrition = db.Column(db.String(3), default='No')  # 'Yes' or 'No'
    department = db.Column(db.String(50))
    job_role = db.Column(db.String(50))
    job_level = db.Column(db.Integer)
    monthly_income = db.Column(db.Integer)
    daily_rate = db.Column(db.Integer)
    distance_from_home = db.Column(db.Integer)
    environment_satisfaction = db.Column(db.Integer)  # 1-4
    job_satisfaction = db.Column(db.Integer)  # 1-4
    job_involvement = db.Column(db.Integer)  # 1-4
    work_life_balance = db.Column(db.Integer)  # 1-4
    overtime = db.Column(db.String(3), default='No')
    num_companies_worked = db.Column(db.Integer)
    total_working_years = db.Column(db.Integer)
    years_at_company = db.Column(db.Integer)
    years_in_current_role = db.Column(db.Integer)
    years_since_last_promotion = db.Column(db.Integer)
    years_with_curr_manager = db.Column(db.Integer)
    performance_rating = db.Column(db.Integer)  # 1-4
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    def __repr__(self):
        return f'<Employee {self.name}>'

    def to_dict(self):
        """Convert employee record to dictionary."""
        return {
            'id': self.id,
            'name': self.name,
            'age': self.age,
            'attrition': self.attrition,
            'department': self.department,
            'job_role': self.job_role,
            'job_level': self.job_level,
            'monthly_income': self.monthly_income,
            'daily_rate': self.daily_rate,
            'distance_from_home': self.distance_from_home,
            'environment_satisfaction': self.environment_satisfaction,
            'job_satisfaction': self.job_satisfaction,
            'job_involvement': self.job_involvement,
            'work_life_balance': self.work_life_balance,
            'overtime': self.overtime,
            'num_companies_worked': self.num_companies_worked,
            'total_working_years': self.total_working_years,
            'years_at_company': self.years_at_company,
            'years_in_current_role': self.years_in_current_role,
            'years_since_last_promotion': self.years_since_last_promotion,
            'years_with_curr_manager': self.years_with_curr_manager,
            'performance_rating': self.performance_rating,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
