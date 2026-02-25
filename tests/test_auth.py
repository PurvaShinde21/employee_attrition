"""Unit tests for authentication routes."""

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


class TestAuth:
    """Test suite for authentication routes."""

    def test_login_page_loads(self, client):
        """Test that login page loads successfully."""
        response = client.get('/login')
        assert response.status_code == 200

    def test_register_page_loads(self, client):
        """Test that register page loads successfully."""
        response = client.get('/register')
        assert response.status_code == 200

    def test_register_new_user(self, client):
        """Test user registration."""
        response = client.post('/register', data={
            'username': 'testuser',
            'email': 'test@example.com',
            'password': 'testpass123'
        }, follow_redirects=True)
        assert response.status_code == 200

    def test_login_invalid_credentials(self, client):
        """Test login with invalid credentials."""
        response = client.post('/login', data={
            'email': 'wrong@example.com',
            'password': 'wrongpass'
        }, follow_redirects=True)
        assert response.status_code == 200

    def test_logout_redirects(self, client):
        """Test that logout redirects to login page."""
        response = client.get('/logout', follow_redirects=True)
        assert response.status_code == 200
