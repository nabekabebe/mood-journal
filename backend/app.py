from flask import Flask, jsonify, session, render_template_string, request
from flask_cors import CORS
import os
import logging
from datetime import datetime

# Import configurations and models
from config import Config
from models import db, User, JournalEntry, PaymentTransaction

# Import route blueprints
from routes.auth import auth_bp
from routes.journal import journal_bp
from routes.payment import payment_bp

def create_app():
    """Create and configure Flask application"""
    app = Flask(__name__, 
                static_folder='../frontend',
                static_url_path='')
    
    # Load configuration
    app.config.from_object(Config)
    
    # Configure logging
    logging.basicConfig(level=logging.INFO)
    app.logger.info('Starting Mood Journal application')
    
    # Initialize extensions
    db.init_app(app)
    CORS(app, origins=app.config['CORS_ORIGINS'], supports_credentials=True)
    
    # Register blueprints
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(journal_bp, url_prefix='/api/journal')
    app.register_blueprint(payment_bp, url_prefix='/api/payment')
    
    # Create database tables
    with app.app_context():
        try:
            db.create_all()
            app.logger.info('Database tables created successfully')
        except Exception as e:
            app.logger.error(f'Error creating database tables: {str(e)}')
    
    # Root route - serve main page
    @app.route('/')
    def index():
        """Serve the main application page"""
        return app.send_static_file('index.html')
    
    # Dashboard route
    @app.route('/dashboard.html')
    def dashboard():
        """Serve the dashboard page"""
        return app.send_static_file('dashboard.html')
    
    # API health check
    @app.route('/api/health')
    def health_check():
        """Health check endpoint"""
        return jsonify({
            'status': 'healthy',
            'timestamp': datetime.utcnow().isoformat(),
            'version': '1.0.0'
        })
    
    # API info endpoint
    @app.route('/api/info')
    def api_info():
        """API information endpoint"""
        return jsonify({
            'name': 'Mood Journal API',
            'version': '1.0.0',
            'description': 'AI-powered mood tracking and journal application',
            'endpoints': {
                'auth': [
                    'POST /api/auth/register',
                    'POST /api/auth/login',
                    'POST /api/auth/logout',
                    'GET /api/auth/me'
                ],
                'journal': [
                    'POST /api/journal/entries',
                    'GET /api/journal/entries',
                    'GET /api/journal/entries/<id>',
                    'PUT /api/journal/entries/<id>',
                    'DELETE /api/journal/entries/<id>',
                    'GET /api/journal/mood-trends'
                ],
                'payment': [
                    'POST /api/payment/initiate-upgrade',
                    'GET /api/payment/plans',
                    'GET /api/payment/history'
                ]
            }
        })
    
    # Admin panel (basic)
    @app.route('/admin')
    def admin_panel():
        """Basic admin panel for demo purposes"""
        if 'user_id' not in session:
            return jsonify({'error': 'Authentication required'}), 401
        
        # Simple admin check (in production, implement proper role-based access)
        user = User.query.get(session['user_id'])
        if not user or user.username not in ['admin', 'demo_user']:
            return jsonify({'error': 'Admin access required'}), 403
        
        # Get basic stats
        total_users = User.query.count()
        total_entries = JournalEntry.query.count()
        total_transactions = PaymentTransaction.query.count()
        pro_users = User.query.filter_by(plan_type='pro').count()
        
        # Recent activity
        recent_entries = JournalEntry.query.order_by(
            JournalEntry.created_at.desc()
        ).limit(10).all()
        
        admin_html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Mood Journal - Admin Panel</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 20px; }}
                .stat {{ background: #f5f5f5; padding: 10px; margin: 10px 0; border-radius: 5px; }}
                .entry {{ border: 1px solid #ddd; padding: 10px; margin: 5px 0; }}
            </style>
        </head>
        <body>
            <h1>Mood Journal - Admin Panel</h1>
            <h2>Statistics</h2>
            <div class="stat">Total Users: {total_users}</div>
            <div class="stat">Total Journal Entries: {total_entries}</div>
            <div class="stat">Total Transactions: {total_transactions}</div>
            <div class="stat">Pro Users: {pro_users}</div>
            
            <h2>Recent Journal Entries (Last 10)</h2>
            {''.join([f'<div class="entry"><strong>User {entry.user_id}</strong> - {entry.created_at.strftime("%Y-%m-%d %H:%M")} - {entry.sentiment_label}<br>{entry.content[:100]}...</div>' for entry in recent_entries])}
            
            <p><a href="/">Back to App</a></p>
        </body>
        </html>
        """
        
        return render_template_string(admin_html)
    
    # Error handlers
    @app.errorhandler(404)
    def not_found(error):
        """Handle 404 errors"""
        if request.path.startswith('/api/'):
            return jsonify({'error': 'API endpoint not found'}), 404
        return app.send_static_file('index.html')  # SPA fallback
    
    @app.errorhandler(500)
    def internal_error(error):
        """Handle 500 errors"""
        db.session.rollback()
        app.logger.error(f'Server Error: {str(error)}')
        return jsonify({'error': 'Internal server error'}), 500
    
    return app

# Create app instance
app = create_app()

if __name__ == '__main__':
    # Get port from environment variable (Render provides this)
    port = int(os.environ.get('PORT', 5000))
    
    # Determine if we're in production
    is_production = os.environ.get('FLASK_ENV') == 'production'
    
    app.run(
        debug=not is_production,
        host='0.0.0.0',
        port=port
    )
