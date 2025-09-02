# 🚀 Installation Guide - Mood Journal

## Quick Start (Recommended)

### 1. Install Dependencies

```bash
cd mood-journal
pip3 install -r requirements.txt
```

### 2. Run the Application

```bash
python3 run.py
```

### 3. Access the App

- **URL**: http://localhost:5000
- **Demo User**: `demo_user` / `password123`

---

## Manual Setup (Alternative)

### Prerequisites

- Python 3.8+ (✅ You have Python 3.9.6)
- pip3 package manager

### Step 1: Install Python Dependencies

```bash
pip3 install Flask==2.3.3
pip3 install Flask-SQLAlchemy==3.0.5
pip3 install Flask-Bcrypt==1.0.1
pip3 install Flask-CORS==4.0.0
pip3 install PyMySQL==1.1.0
pip3 install requests==2.31.0
pip3 install python-dotenv==1.0.0
pip3 install cryptography==41.0.7
```

### Step 2: Run the Backend

```bash
cd backend
python3 app.py
```

### Step 3: Test the Application

- Visit: http://localhost:5000
- Should see the Mood Journal landing page
- Click "Demo User" for instant access

---

## Verification Commands

### Check Python Version

```bash
python3 --version
# Should show: Python 3.8+
```

### Test Flask Installation

```bash
python3 -c "import flask; print('Flask version:', flask.__version__)"
```

### Test Database Creation

```bash
cd backend
python3 -c "
from app import create_app
from models import db
app = create_app()
with app.app_context():
    db.create_all()
print('✅ Database setup complete')
"
```

---

## Troubleshooting

### Issue: "Module not found" errors

**Solution**: Install missing dependencies

```bash
pip3 install -r requirements.txt
```

### Issue: "Permission denied" on macOS

**Solution**: Use user installation

```bash
pip3 install --user -r requirements.txt
```

### Issue: Port 5000 already in use

**Solution**: Use a different port

```bash
# Edit backend/app.py, change:
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Issue: Database connection errors

**Solution**: The app uses SQLite by default (no setup needed)

- Database file: `mood_journal.db`
- Automatically created on first run

---

## Production Deployment

### Environment Variables

Create `.env` file:

```env
FLASK_SECRET_KEY=your-production-secret-key
DATABASE_URL=your-database-connection-string
HUGGINGFACE_API_KEY=your-huggingface-key
INTASEND_PUBLISHABLE_KEY=your-intasend-key
INTASEND_SECRET_KEY=your-intasend-secret
```

### Deploy to Heroku

```bash
# Install Heroku CLI
# Login to Heroku
heroku login

# Create app
heroku create mood-journal-app

# Set environment variables
heroku config:set FLASK_SECRET_KEY=your-secret-key
heroku config:set DATABASE_URL=your-database-url

# Deploy
git push heroku main
```

### Deploy to Railway

```bash
# Install Railway CLI
npm install -g @railway/cli

# Login and deploy
railway login
railway init
railway up
```

---

## Features Overview

### ✅ What Works Out of the Box

- ✅ User registration and authentication
- ✅ Journal entry creation and storage
- ✅ AI sentiment analysis (demo mode)
- ✅ Mood visualization charts
- ✅ Entry history and filtering
- ✅ Payment demo simulation
- ✅ Responsive design
- ✅ Security features

### 🔧 What Needs API Keys for Full Functionality

- **Hugging Face**: Real AI sentiment analysis
- **IntaSend**: Actual payment processing

### 📱 Demo Features

- Sample user accounts with data
- AI sentiment analysis fallback
- Payment simulation interface
- Admin panel for viewing metrics

---

## Architecture Summary

```
Frontend (HTML/CSS/JS) → Flask Backend → SQLite Database
                     ↓
              AI Sentiment Analysis
                     ↓
             Payment Integration (Demo)
```

**Tech Stack**:

- Frontend: Vanilla HTML5/CSS3/JavaScript + Chart.js
- Backend: Python Flask + SQLAlchemy
- Database: SQLite (default) or MySQL (production)
- AI: Hugging Face Transformers API
- Payments: IntaSend for African markets

---

## Next Steps After Installation

1. **Explore the Demo**

   - Try the journal entry with AI feedback
   - View mood trends in the charts
   - Test the payment simulation

2. **Customize for Your Needs**

   - Add your Hugging Face API key for real AI
   - Configure IntaSend for actual payments
   - Modify the UI colors/branding

3. **Deploy to Production**

   - Choose a cloud platform (Heroku, Railway, etc.)
   - Set up a production database
   - Configure custom domain

4. **Scale the Application**
   - Add user analytics
   - Implement additional languages
   - Add more AI features

---

**🎉 That's it! You now have a fully functional AI-powered mood journal application running locally.**

For questions or issues, check the documentation in the `docs/` folder or the comprehensive `README.md` file.
