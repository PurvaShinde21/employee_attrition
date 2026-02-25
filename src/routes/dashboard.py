"""Dashboard routes — analytics and visualizations."""

from flask import Blueprint, render_template, jsonify
from flask_login import login_required
from src.app import db
from src.models.employee import Employee

dashboard_bp = Blueprint('dashboard', __name__)


@dashboard_bp.route('/')
@dashboard_bp.route('/dashboard')
@login_required
def index():
    """Render the main analytics dashboard."""
    return render_template('dashboard.html')


@dashboard_bp.route('/api/dashboard-stats')
@login_required
def dashboard_stats():
    """Return dashboard statistics as JSON for Chart.js."""
    total_employees = Employee.query.count()
    attrition_count = Employee.query.filter_by(attrition='Yes').count()
    active_count = total_employees - attrition_count
    attrition_rate = round((attrition_count / total_employees * 100), 2) if total_employees > 0 else 0

    # Department-wise attrition
    departments = db.session.query(
        Employee.department,
        db.func.count(Employee.id),
        db.func.sum(db.case((Employee.attrition == 'Yes', 1), else_=0))
    ).group_by(Employee.department).all()

    dept_data = {
        'labels': [d[0] for d in departments],
        'total': [d[1] for d in departments],
        'attrition': [int(d[2]) for d in departments]
    }

    # Job satisfaction distribution
    satisfaction = db.session.query(
        Employee.job_satisfaction,
        db.func.count(Employee.id)
    ).group_by(Employee.job_satisfaction).all()

    satisfaction_data = {
        'labels': [f'Level {s[0]}' for s in satisfaction],
        'values': [s[1] for s in satisfaction]
    }

    return jsonify({
        'total_employees': total_employees,
        'attrition_count': attrition_count,
        'active_count': active_count,
        'attrition_rate': attrition_rate,
        'department_data': dept_data,
        'satisfaction_data': satisfaction_data
    })
