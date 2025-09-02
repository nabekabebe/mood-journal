#!/bin/bash
# Production startup script for Mood Journal

echo "🚀 Starting Mood Journal in production mode..."

# Set production environment
export FLASK_ENV=production
export PYTHONPATH=/app

# Initialize database if needed
echo "📁 Initializing database..."
python -c "
import sys
sys.path.append('/app')
from backend.app import create_app
from backend.models import db

app = create_app()
with app.app_context():
    db.create_all()
    print('✅ Database initialized')
"

# Start the application
echo "🌐 Starting Flask application..."
exec python backend/app.py
