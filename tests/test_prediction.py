"""Unit tests for prediction routes and ML model."""

import pytest
from src.app import create_app, db


@pytest.fixture
def app():
    """Create test application."""
    app = create_app('testing')
    app.config['WTF_CSRF_ENABLED'] = False  # Disable CSRF for testing
    with app.app_context():
        db.create_all()
        yield app
        db.drop_all()


@pytest.fixture
def client(app):
    """Create test client."""
    return app.test_client()


class TestPrediction:
    """Test suite for prediction functionality."""

    def test_predict_page_requires_login(self, client):
        """Test that prediction page requires authentication."""
        response = client.get('/predict')
        assert response.status_code == 302  # Redirect to login

    def test_api_predict_requires_login(self, client):
        """Test that API prediction endpoint requires authentication."""
        response = client.post('/api/predict', json={})
        assert response.status_code == 302


class TestMLModel:
    """Test suite for ML model components."""

    def test_preprocessing_import(self):
        """Test that preprocessing module can be imported."""
        from src.ml.preprocessing import load_and_clean_data, encode_features
        assert callable(load_and_clean_data)
        assert callable(encode_features)

    def test_predict_import(self):
        """Test that prediction module can be imported."""
        from src.ml.predict import predict_attrition
        assert callable(predict_attrition)

    def test_prediction_output_structure(self):
        """Test that prediction returns expected structure with all fields."""
        import os
        if not os.path.exists('models/attrition_model.pkl'):
            pytest.skip('Trained model not found — run train.py first')

        from src.ml.predict import predict_attrition

        # Sample employee with ALL 30 features the model expects
        sample_employee = {
            'Age': 35,
            'BusinessTravel': 'Travel_Rarely',
            'DailyRate': 800,
            'Department': 'Research & Development',
            'DistanceFromHome': 10,
            'Education': 3,
            'EducationField': 'Life Sciences',
            'EnvironmentSatisfaction': 3,
            'Gender': 'Male',
            'HourlyRate': 65,
            'JobInvolvement': 3,
            'JobLevel': 2,
            'JobRole': 'Research Scientist',
            'JobSatisfaction': 3,
            'MaritalStatus': 'Married',
            'MonthlyIncome': 5000,
            'MonthlyRate': 14000,
            'NumCompaniesWorked': 2,
            'OverTime': 'No',
            'PercentSalaryHike': 13,
            'PerformanceRating': 3,
            'RelationshipSatisfaction': 3,
            'StockOptionLevel': 1,
            'TotalWorkingYears': 10,
            'TrainingTimesLastYear': 3,
            'WorkLifeBalance': 3,
            'YearsAtCompany': 5,
            'YearsInCurrentRole': 3,
            'YearsSinceLastPromotion': 1,
            'YearsWithCurrManager': 3,
        }

        result = predict_attrition(sample_employee)

        # Verify output structure
        assert 'prediction' in result
        assert result['prediction'] in ('Yes', 'No')
        assert 'probability' in result
        assert 0 <= result['probability'] <= 100
        assert 'risk_level' in result
        assert result['risk_level'] in ('Low', 'Medium', 'High')
        assert 'details' in result
        assert 'stay_probability' in result['details']
        assert 'leave_probability' in result['details']

        # Probabilities should sum to ~100
        total = result['details']['stay_probability'] + result['details']['leave_probability']
        assert abs(total - 100.0) < 1.0

    def test_prediction_with_high_risk_employee(self):
        """Test that a high-risk profile gets higher attrition probability."""
        import os
        if not os.path.exists('models/attrition_model.pkl'):
            pytest.skip('Trained model not found — run train.py first')

        from src.ml.predict import predict_attrition

        # High-risk profile: young, single, low satisfaction, overtime, frequent travel
        high_risk = {
            'Age': 25,
            'BusinessTravel': 'Travel_Frequently',
            'DailyRate': 300,
            'Department': 'Sales',
            'DistanceFromHome': 25,
            'Education': 1,
            'EducationField': 'Marketing',
            'EnvironmentSatisfaction': 1,
            'Gender': 'Male',
            'HourlyRate': 30,
            'JobInvolvement': 1,
            'JobLevel': 1,
            'JobRole': 'Sales Representative',
            'JobSatisfaction': 1,
            'MaritalStatus': 'Single',
            'MonthlyIncome': 2000,
            'MonthlyRate': 5000,
            'NumCompaniesWorked': 5,
            'OverTime': 'Yes',
            'PercentSalaryHike': 11,
            'PerformanceRating': 3,
            'RelationshipSatisfaction': 1,
            'StockOptionLevel': 0,
            'TotalWorkingYears': 3,
            'TrainingTimesLastYear': 0,
            'WorkLifeBalance': 1,
            'YearsAtCompany': 1,
            'YearsInCurrentRole': 0,
            'YearsSinceLastPromotion': 0,
            'YearsWithCurrManager': 0,
        }

        # Low-risk profile: senior, married, high satisfaction, no overtime
        low_risk = {
            'Age': 45,
            'BusinessTravel': 'Non-Travel',
            'DailyRate': 1200,
            'Department': 'Research & Development',
            'DistanceFromHome': 2,
            'Education': 4,
            'EducationField': 'Life Sciences',
            'EnvironmentSatisfaction': 4,
            'Gender': 'Female',
            'HourlyRate': 90,
            'JobInvolvement': 4,
            'JobLevel': 4,
            'JobRole': 'Research Director',
            'JobSatisfaction': 4,
            'MaritalStatus': 'Married',
            'MonthlyIncome': 15000,
            'MonthlyRate': 20000,
            'NumCompaniesWorked': 1,
            'OverTime': 'No',
            'PercentSalaryHike': 20,
            'PerformanceRating': 4,
            'RelationshipSatisfaction': 4,
            'StockOptionLevel': 3,
            'TotalWorkingYears': 20,
            'TrainingTimesLastYear': 3,
            'WorkLifeBalance': 4,
            'YearsAtCompany': 15,
            'YearsInCurrentRole': 10,
            'YearsSinceLastPromotion': 1,
            'YearsWithCurrManager': 8,
        }

        result_high = predict_attrition(high_risk)
        result_low = predict_attrition(low_risk)

        # High-risk employee should have higher attrition probability
        assert result_high['probability'] > result_low['probability'], (
            f"High-risk ({result_high['probability']}%) should be > "
            f"Low-risk ({result_low['probability']}%)"
        )
