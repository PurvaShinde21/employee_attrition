"""Prediction routes — ML model inference API."""

from flask import Blueprint, render_template, request, jsonify
from flask_login import login_required
from src.ml.predict import predict_attrition

prediction_bp = Blueprint('prediction', __name__)


@prediction_bp.route('/predict', methods=['GET', 'POST'])
@login_required
def predict():
    """Render prediction form and handle prediction requests."""
    result = None

    if request.method == 'POST':
        try:
            employee_data = {
                # Numeric features
                'Age': int(request.form.get('age', 0)),
                'DailyRate': int(request.form.get('daily_rate', 0)),
                'DistanceFromHome': int(request.form.get('distance_from_home', 0)),
                'Education': int(request.form.get('education', 1)),
                'EnvironmentSatisfaction': int(request.form.get('environment_satisfaction', 1)),
                'HourlyRate': int(request.form.get('hourly_rate', 0)),
                'JobInvolvement': int(request.form.get('job_involvement', 1)),
                'JobLevel': int(request.form.get('job_level', 1)),
                'JobSatisfaction': int(request.form.get('job_satisfaction', 1)),
                'MonthlyIncome': int(request.form.get('monthly_income', 0)),
                'MonthlyRate': int(request.form.get('monthly_rate', 0)),
                'NumCompaniesWorked': int(request.form.get('num_companies_worked', 0)),
                'PercentSalaryHike': int(request.form.get('percent_salary_hike', 0)),
                'PerformanceRating': int(request.form.get('performance_rating', 3)),
                'RelationshipSatisfaction': int(request.form.get('relationship_satisfaction', 1)),
                'StockOptionLevel': int(request.form.get('stock_option_level', 0)),
                'TotalWorkingYears': int(request.form.get('total_working_years', 0)),
                'TrainingTimesLastYear': int(request.form.get('training_times_last_year', 0)),
                'WorkLifeBalance': int(request.form.get('work_life_balance', 1)),
                'YearsAtCompany': int(request.form.get('years_at_company', 0)),
                'YearsInCurrentRole': int(request.form.get('years_in_current_role', 0)),
                'YearsSinceLastPromotion': int(request.form.get('years_since_last_promotion', 0)),
                'YearsWithCurrManager': int(request.form.get('years_with_curr_manager', 0)),
                # Categorical features
                'BusinessTravel': request.form.get('business_travel', 'Travel_Rarely'),
                'Department': request.form.get('department', 'Research & Development'),
                'EducationField': request.form.get('education_field', 'Life Sciences'),
                'Gender': request.form.get('gender', 'Male'),
                'JobRole': request.form.get('job_role', 'Laboratory Technician'),
                'MaritalStatus': request.form.get('marital_status', 'Single'),
                'OverTime': request.form.get('overtime', 'No'),
            }
            result = predict_attrition(employee_data)
        except Exception as e:
            result = {'error': str(e)}

    return render_template('predict.html', result=result)


@prediction_bp.route('/api/predict', methods=['POST'])
@login_required
def api_predict():
    """REST API endpoint for attrition prediction."""
    try:
        data = request.get_json()
        result = predict_attrition(data)
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 400
