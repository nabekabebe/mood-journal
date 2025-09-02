# Mood Journal - AI-Powered Emotion Tracker

> **UN SDG 3: Good Health and Well-being** - Supporting mental wellness through daily journaling and AI-driven emotional insights.

A beginner-friendly full-stack web application that helps users track their daily emotions through journaling, visualize mood trends, and receive encouraging AI-powered sentiment feedback.

![Mood Journal Hero](https://img.shields.io/badge/Status-Demo%20Ready-brightgreen)
![Python](https://img.shields.io/badge/Python-3.8+-blue)
![Flask](https://img.shields.io/badge/Flask-2.3+-lightgrey)
![JavaScript](https://img.shields.io/badge/JavaScript-ES6+-yellow)

## ✨ Features

### 🎯 Core Functionality

- **Daily Journaling**: User-friendly form for writing daily journal entries
- **AI Sentiment Analysis**: Real-time emotion analysis using Hugging Face API
- **Mood Trends Visualization**: Interactive charts showing mood patterns over time
- **Responsive Design**: Beautiful, calming UI that works on all devices
- **Secure Authentication**: Password hashing with bcrypt and session management

### 🤖 AI Integration

- **Hugging Face Sentiment API**: Analyzes journal entries for emotional sentiment
- **Friendly Feedback**: Encouraging messages based on mood detection
- **Confidence Scoring**: Shows AI confidence levels for transparency

### 💳 Payment Integration

- **IntaSend Integration**: Secure payment processing for African markets
- **Free & Pro Plans**: Tiered features with upgrade options
- **Demo Mode**: Test payment flows without real transactions

### 📊 Analytics & Insights

- **Mood Charts**: Line charts showing sentiment trends over time
- **Sentiment Distribution**: Pie charts breaking down emotional patterns
- **Entry History**: Searchable and filterable journal entry history
- **Export Options** (Pro): Download journal entries as CSV/PDF

## 🛠️ Tech Stack

### Frontend

- **HTML5/CSS3**: Modern, responsive design with CSS Grid and Flexbox
- **JavaScript (ES6+)**: Vanilla JS for optimal performance
- **Chart.js**: Beautiful, interactive mood visualization charts
- **Font Awesome**: Professional icons throughout the interface

### Backend

- **Python 3.8+**: Core programming language
- **Flask 2.3+**: Lightweight web framework
- **SQLAlchemy**: Database ORM for MySQL operations
- **Flask-Bcrypt**: Secure password hashing
- **Flask-CORS**: Cross-origin resource sharing

### Database

- **MySQL**: Relational database for user data and journal entries
- **Indexes**: Optimized queries for performance
- **Foreign Keys**: Data integrity and relationships

### AI & APIs

- **Hugging Face**: Pre-trained sentiment analysis models
- **IntaSend**: Payment processing for African markets
- **REST APIs**: Clean, documented endpoint design

## 📂 Project Structure

```
mood-journal/
│
├── backend/                 # Flask backend application
│   ├── app.py              # Main Flask application
│   ├── config.py           # Configuration settings
│   ├── models.py           # Database models (SQLAlchemy)
│   ├── routes/             # API route blueprints
│   │   ├── auth.py         # Authentication endpoints
│   │   ├── journal.py      # Journal CRUD operations
│   │   └── payment.py      # Payment processing
│   └── utils/              # Utility modules
│       ├── security.py     # Security helpers (validation, hashing)
│       └── sentiment.py    # Hugging Face API integration
│
├── frontend/               # Frontend web application
│   ├── index.html          # Landing page with auth forms
│   ├── dashboard.html      # Main dashboard interface
│   ├── styles.css          # Modern CSS with variables
│   └── scripts.js          # Frontend JavaScript logic
│
├── database/               # Database setup
│   └── schema.sql          # MySQL schema and sample data
│
├── docs/                   # Documentation
│   ├── README.md           # This file
│   ├── DEMO_GUIDE.md       # Step-by-step demo instructions
│   └── PITCH.md            # Project pitch and problem statement
│
├── requirements.txt        # Python dependencies
└── .env.example           # Environment variables template
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- MySQL 5.7 or higher
- Modern web browser
- Internet connection (for AI API calls)

### Installation

1. **Clone and Setup**

   ```bash
   git clone <repository-url>
   cd mood-journal

   # Create virtual environment
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate

   # Install dependencies
   pip install -r requirements.txt
   ```

2. **Database Setup**

   ```bash
   # Create MySQL database
   mysql -u root -p
   CREATE DATABASE mood_journal;
   exit

   # Import schema
   mysql -u root -p mood_journal < database/schema.sql
   ```

3. **Environment Configuration**

   ```bash
   # Copy environment template
   cp .env.example .env

   # Edit .env with your actual values:
   # - Database connection string
   # - Hugging Face API key
   # - IntaSend API keys
   ```

4. **Run the Application**

   ```bash
   cd backend
   python app.py
   ```

5. **Access the App**
   - Open http://localhost:5000 in your browser
   - Use demo credentials: `demo_user` / `password123`

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the project root:

```env
# Flask Configuration
FLASK_SECRET_KEY=your-super-secret-key-change-in-production

# Database Configuration
DATABASE_URL=mysql://username:password@localhost/mood_journal

# Hugging Face API
HUGGINGFACE_API_KEY=your-huggingface-api-key

# IntaSend Payment (African Markets)
INTASEND_PUBLISHABLE_KEY=your-intasend-publishable-key
INTASEND_SECRET_KEY=your-intasend-secret-key
INTASEND_TEST_MODE=true
```

### Getting API Keys

1. **Hugging Face API**:

   - Sign up at https://huggingface.co/
   - Go to Settings > Access Tokens
   - Create a new token with "Read" permissions

2. **IntaSend API**:
   - Sign up at https://intasend.com/
   - Navigate to Developer Dashboard
   - Get your publishable and secret keys

## 📱 Usage

### For Users

1. **Getting Started**

   - Visit the landing page
   - Click "Get Started" to create an account
   - Or use "Demo User" for immediate access

2. **Daily Journaling**

   - Write about your day in the journal form
   - Click "Analyze My Mood" to get AI feedback
   - See encouraging messages based on your emotions

3. **Tracking Progress**

   - View mood trends in interactive charts
   - Browse your journal history
   - Filter entries by sentiment

4. **Upgrading to Pro**
   - Click "Upgrade" in the sidebar
   - Complete payment through IntaSend
   - Unlock unlimited history and export features

### For Developers

1. **API Endpoints**

   - Authentication: `/api/auth/*`
   - Journal Operations: `/api/journal/*`
   - Payment Processing: `/api/payment/*`
   - Health Check: `/api/health`

2. **Database Operations**

   - Models use SQLAlchemy ORM
   - Automatic relationship management
   - Built-in data validation

3. **Security Features**
   - CSRF protection via Flask sessions
   - SQL injection prevention
   - Input sanitization and validation
   - Password hashing with bcrypt

## 🎨 Design Philosophy

### UI/UX Principles

- **Calming Colors**: Pastel gradients that promote peace and reflection
- **Intuitive Navigation**: Clear visual hierarchy and easy-to-understand icons
- **Responsive Design**: Seamless experience across desktop, tablet, and mobile
- **Accessibility**: High contrast ratios and keyboard navigation support

### Technical Principles

- **Beginner-Friendly**: Clear code structure and comprehensive documentation
- **Security-First**: Input validation, secure authentication, and data protection
- **Performance**: Optimized queries, efficient frontend, and minimal dependencies
- **Scalability**: Modular architecture ready for growth

## 🔒 Security Features

- **Password Security**: bcrypt hashing with salt
- **Session Management**: Secure Flask sessions with CSRF protection
- **Input Validation**: Server-side validation for all user inputs
- **SQL Injection Prevention**: SQLAlchemy ORM with parameterized queries
- **XSS Protection**: HTML escaping and content sanitization
- **API Rate Limiting**: Protection against abuse (ready for implementation)

## 📊 Demo Data

The application includes sample data for demonstration:

- **Demo User**: `demo_user` / `password123` (Free Plan)
- **Pro User**: `pro_user` / `password123` (Pro Plan)
- **Sample Entries**: 5 journal entries with varied sentiment
- **Payment Transactions**: Demo payment history

## 🌍 Deployment

### Local Development

```bash
python backend/app.py
# Access at http://localhost:5000
```

### Production Deployment

1. **Environment Setup**

   - Set production environment variables
   - Use a production-grade WSGI server (Gunicorn)
   - Configure reverse proxy (Nginx)

2. **Database**

   - Use managed MySQL service (AWS RDS, Google Cloud SQL)
   - Set up database backups
   - Configure connection pooling

3. **Cloud Platforms**
   - **Heroku**: Easy deployment with MySQL add-on
   - **Railway**: Modern deployment platform
   - **DigitalOcean**: App Platform with managed database
   - **AWS**: EC2 with RDS for full control

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Guidelines

- Follow PEP 8 for Python code
- Use meaningful commit messages
- Add tests for new features
- Update documentation as needed

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Hugging Face**: For providing accessible AI sentiment analysis
- **IntaSend**: For enabling secure payments in African markets
- **Chart.js**: For beautiful, responsive data visualization
- **Flask Community**: For the excellent web framework and extensions
- **UN SDG 3**: For inspiring this focus on mental health and well-being

## 📞 Support

- **Documentation**: Check the `/docs` folder for detailed guides
- **Issues**: Report bugs or request features via GitHub Issues
- **Demo**: Try the live demo at [your-deployment-url]
- **Contact**: [your-email@example.com]

---

**Built with ❤️ for mental wellness and emotional growth**

_Supporting UN Sustainable Development Goal 3: Ensure healthy lives and promote well-being for all at all ages_
