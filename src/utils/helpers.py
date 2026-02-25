"""Utility helper functions."""

import os
from functools import wraps
from flask import flash, redirect, url_for
from flask_login import current_user


def admin_required(f):
    """Decorator to restrict access to admin users only."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_admin():
            flash('You do not have permission to access this page.', 'danger')
            return redirect(url_for('dashboard.index'))
        return f(*args, **kwargs)
    return decorated_function


def get_model_path():
    """Get the path to the trained model file."""
    return os.getenv('MODEL_PATH', 'models/attrition_model.pkl')


def format_percentage(value):
    """Format a float value as percentage string."""
    return f'{value:.1f}%'
