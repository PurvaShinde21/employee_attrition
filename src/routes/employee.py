"""Employee management routes — CRUD operations and reports."""

from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required
from sqlalchemy import func
from src.app import db
from src.models.employee import Employee

employee_bp = Blueprint('employee', __name__)


@employee_bp.route('/employees')
@login_required
def list_employees():
    """List all employees with search and pagination."""
    page = request.args.get('page', 1, type=int)
    search = request.args.get('search', '')

    query = Employee.query
    if search:
        query = query.filter(
            db.or_(
                Employee.name.ilike(f'%{search}%'),
                Employee.department.ilike(f'%{search}%'),
                Employee.job_role.ilike(f'%{search}%')
            )
        )

    employees = query.order_by(Employee.id.asc()).paginate(
        page=page, per_page=15, error_out=False
    )
    return render_template('employees.html', employees=employees, search=search)


@employee_bp.route('/employees/add', methods=['GET', 'POST'])
@login_required
def add_employee():
    """Add a new employee record."""
    if request.method == 'POST':
        # Basic validation
        name = request.form.get('name', '').strip()
        if not name:
            flash('Employee name is required.', 'danger')
            return render_template('add_employee.html')

        def _int(key, default=0):
            """Safely parse a form integer, falling back to default."""
            try:
                return int(request.form.get(key, default))
            except (ValueError, TypeError):
                return default

        age = _int('age')
        if age < 18 or age > 70:
            flash('Age must be between 18 and 70.', 'danger')
            return render_template('add_employee.html')

        employee = Employee(
            name=name,
            age=age,
            department=request.form.get('department', ''),
            job_role=request.form.get('job_role', ''),
            job_level=_int('job_level', 1),
            monthly_income=_int('monthly_income'),
            daily_rate=_int('daily_rate'),
            distance_from_home=_int('distance_from_home'),
            environment_satisfaction=_int('environment_satisfaction', 1),
            job_satisfaction=_int('job_satisfaction', 1),
            job_involvement=_int('job_involvement', 1),
            work_life_balance=_int('work_life_balance', 1),
            overtime=request.form.get('overtime', 'No'),
            num_companies_worked=_int('num_companies_worked'),
            total_working_years=_int('total_working_years'),
            years_at_company=_int('years_at_company'),
            years_in_current_role=_int('years_in_current_role'),
            years_since_last_promotion=_int('years_since_last_promotion'),
            years_with_curr_manager=_int('years_with_curr_manager'),
            attrition=request.form.get('attrition', 'No'),
            performance_rating=_int('performance_rating', 3),
        )
        db.session.add(employee)
        db.session.commit()
        flash('Employee added successfully!', 'success')
        return redirect(url_for('employee.list_employees'))

    return render_template('add_employee.html')


@employee_bp.route('/employees/<int:id>/delete', methods=['POST'])
@login_required
def delete_employee(id):
    """Delete an employee record."""
    employee = Employee.query.get_or_404(id)
    db.session.delete(employee)
    db.session.commit()
    flash('Employee record deleted.', 'info')
    return redirect(url_for('employee.list_employees'))


@employee_bp.route('/reports')
@login_required
def reports():
    """Render the reports page with real-time statistics."""
    total = Employee.query.count()
    attrition_count = Employee.query.filter_by(attrition='Yes').count()
    active_count = total - attrition_count
    attrition_rate = round(attrition_count / total * 100, 1) if total > 0 else 0

    # Department breakdown
    dept_stats = db.session.query(
        Employee.department,
        func.count(Employee.id).label('total'),
        func.sum(db.case((Employee.attrition == 'Yes', 1), else_=0)).label('left')
    ).group_by(Employee.department).order_by(func.count(Employee.id).desc()).all()

    # Job role breakdown (top 10)
    role_stats = db.session.query(
        Employee.job_role,
        func.count(Employee.id).label('total'),
        func.sum(db.case((Employee.attrition == 'Yes', 1), else_=0)).label('left')
    ).group_by(Employee.job_role).order_by(func.count(Employee.id).desc()).limit(10).all()

    # Overtime impact
    overtime_yes_total = Employee.query.filter_by(overtime='Yes').count()
    overtime_yes_left  = Employee.query.filter_by(overtime='Yes', attrition='Yes').count()
    overtime_no_total  = Employee.query.filter_by(overtime='No').count()
    overtime_no_left   = Employee.query.filter_by(overtime='No', attrition='Yes').count()

    # Avg monthly income
    avg_income_active = db.session.query(
        func.avg(Employee.monthly_income)
    ).filter_by(attrition='No').scalar() or 0
    avg_income_left = db.session.query(
        func.avg(Employee.monthly_income)
    ).filter_by(attrition='Yes').scalar() or 0

    # Satisfaction breakdown
    satisfaction_stats = db.session.query(
        Employee.job_satisfaction,
        func.count(Employee.id).label('total'),
        func.sum(db.case((Employee.attrition == 'Yes', 1), else_=0)).label('left')
    ).group_by(Employee.job_satisfaction).order_by(Employee.job_satisfaction).all()

    # Performance rating breakdown
    perf_stats = db.session.query(
        Employee.performance_rating,
        func.count(Employee.id).label('total'),
        func.sum(db.case((Employee.attrition == 'Yes', 1), else_=0)).label('left')
    ).group_by(Employee.performance_rating).order_by(Employee.performance_rating).all()

    stats = {
        'total': total,
        'attrition_count': attrition_count,
        'active_count': active_count,
        'attrition_rate': attrition_rate,
        'avg_income_active': round(avg_income_active),
        'avg_income_left': round(avg_income_left),
        'overtime_yes_rate': round(overtime_yes_left / overtime_yes_total * 100, 1) if overtime_yes_total else 0,
        'overtime_no_rate':  round(overtime_no_left  / overtime_no_total  * 100, 1) if overtime_no_total  else 0,
    }

    return render_template(
        'report.html',
        stats=stats,
        dept_stats=dept_stats,
        role_stats=role_stats,
        satisfaction_stats=satisfaction_stats,
        perf_stats=perf_stats,
    )


@employee_bp.route('/api/employees')
@login_required
def api_employees():
    """JSON API: paginated employee list."""
    page  = request.args.get('page', 1, type=int)
    search = request.args.get('search', '')
    query = Employee.query
    if search:
        query = query.filter(
            db.or_(
                Employee.name.ilike(f'%{search}%'),
                Employee.department.ilike(f'%{search}%'),
                Employee.job_role.ilike(f'%{search}%')
            )
        )
    result = query.paginate(page=page, per_page=15, error_out=False)
    return jsonify({
        'employees': [e.to_dict() for e in result.items],
        'total': result.total,
        'pages': result.pages,
        'current_page': result.page,
    })
