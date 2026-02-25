"""Database initialization script with error handling and migration support."""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.app import create_app, db


def setup_database():
    """Create all database tables with error handling."""
    app = create_app()

    try:
        with app.app_context():
            # Test the database connection first
            db.engine.connect()
            print('✅ Database connection successful!')

            # Create all tables
            db.create_all()
            print('✅ Database tables created successfully!')
            print(f'   Database: {app.config["SQLALCHEMY_DATABASE_URI"]}')

            # List created tables
            from sqlalchemy import inspect
            inspector = inspect(db.engine)
            tables = inspector.get_table_names()
            print(f'   Tables: {", ".join(tables)}')

    except Exception as e:
        print(f'❌ Database setup failed: {e}')
        print('\nTroubleshooting tips:')
        print('  1. Check that MySQL is running')
        print('  2. Verify credentials in .env file')
        print('  3. Ensure the database exists:')
        print(f'     CREATE DATABASE {os.getenv("DB_NAME", "employee_attrition")};')
        sys.exit(1)


if __name__ == '__main__':
    setup_database()
