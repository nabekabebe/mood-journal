#!/usr/bin/env python3
"""
Mood Journal Application Launcher
Run this script to start the application with proper setup
"""

import os
import sys
import subprocess
from pathlib import Path

def check_python_version():
    """Check if Python version is 3.8 or higher"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        print(f"Current version: {sys.version}")
        sys.exit(1)
    print(f"✅ Python version: {sys.version_info.major}.{sys.version_info.minor}")

def check_dependencies():
    """Check if required dependencies are installed"""
    required_packages = [
        'flask',
        'flask_sqlalchemy',
        'flask_bcrypt',
        'flask_cors',
        'pymysql',
        'requests',
        'python-dotenv'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
            print(f"✅ {package} is installed")
        except ImportError:
            missing_packages.append(package)
            print(f"❌ {package} is missing")
    
    if missing_packages:
        print(f"\n📦 Installing missing packages...")
        try:
            subprocess.check_call([sys.executable, '-m', 'pip', 'install'] + missing_packages)
            print("✅ All dependencies installed successfully")
        except subprocess.CalledProcessError:
            print("❌ Failed to install dependencies")
            print("Please run: pip install -r requirements.txt")
            sys.exit(1)

def setup_environment():
    """Setup environment variables if .env doesn't exist"""
    env_file = Path('.env')
    env_example = Path('.env.example')
    
    if not env_file.exists():
        if env_example.exists():
            print("📝 Creating .env file from template...")
            with open(env_example, 'r') as example:
                content = example.read()
            
            # Set some default values for demo
            content = content.replace('your-super-secret-key-change-in-production', 'demo-secret-key-for-development')
            content = content.replace('mysql://username:password@localhost/mood_journal', 'sqlite:///mood_journal.db')
            content = content.replace('your-huggingface-api-key', 'demo-key')
            content = content.replace('your-intasend-publishable-key', 'demo-publishable-key')
            content = content.replace('your-intasend-secret-key', 'demo-secret-key')
            
            with open(env_file, 'w') as env:
                env.write(content)
            
            print("✅ .env file created with demo values")
            print("💡 Edit .env file to add your actual API keys for full functionality")
        else:
            print("⚠️  No .env.example file found, creating basic .env")
            with open(env_file, 'w') as env:
                env.write("""FLASK_SECRET_KEY=demo-secret-key-for-development
DATABASE_URL=sqlite:///mood_journal.db
HUGGINGFACE_API_KEY=demo-key
INTASEND_PUBLISHABLE_KEY=demo-publishable-key
INTASEND_SECRET_KEY=demo-secret-key
INTASEND_TEST_MODE=true
""")
            print("✅ Basic .env file created")

def check_database():
    """Check database connection and create tables if needed"""
    print("🗄️  Checking database connection...")
    
    # Import here to avoid circular imports
    sys.path.append('backend')
    try:
        from backend.app import create_app
        from backend.models import db
        
        app = create_app()
        with app.app_context():
            db.create_all()
            print("✅ Database tables created/verified")
            
    except Exception as e:
        print(f"⚠️  Database setup warning: {str(e)}")
        print("💡 The app will use SQLite by default for demo purposes")

def start_application():
    """Start the Flask application"""
    print("\n🚀 Starting Mood Journal application...")
    print("📱 Access the app at: http://localhost:5000")
    print("👤 Demo credentials: demo_user / password123")
    print("⚡ Press Ctrl+C to stop the server\n")
    
    # Change to backend directory and run the app
    os.chdir('backend')
    
    try:
        from app import app
        app.run(debug=True, host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        print("\n👋 Mood Journal application stopped")
    except Exception as e:
        print(f"❌ Error starting application: {str(e)}")
        sys.exit(1)

def main():
    """Main function to run all setup checks and start the app"""
    print("🌟 Mood Journal - AI-Powered Emotion Tracker")
    print("=" * 50)
    
    # Run all checks
    check_python_version()
    check_dependencies()
    setup_environment()
    check_database()
    
    # Start the application
    start_application()

if __name__ == "__main__":
    main()
