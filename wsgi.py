"""
WSGI entry point for production deployment.
This file is used by production WSGI servers like Gunicorn.
"""

import os
import sys
from web_app import app

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(__file__))

# Set production configuration
app.config['DEBUG'] = False
app.config['TESTING'] = False

# Use environment variable for secret key in production
app.secret_key = os.environ.get('SECRET_KEY', 'change-this-in-production-please')

# Create uploads directory if it doesn't exist
os.makedirs('uploads', exist_ok=True)

if __name__ == "__main__":
    app.run()