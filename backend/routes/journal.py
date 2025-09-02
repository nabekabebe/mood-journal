from flask import Blueprint, request, jsonify, session, current_app
from datetime import datetime, timedelta
from models import db, User, JournalEntry
from utils.security import (
    login_required, validate_api_request, sanitize_input, validate_journal_content
)
from utils.sentiment import sentiment_analyzer

journal_bp = Blueprint('journal', __name__)

@journal_bp.route('/entries', methods=['POST'])
@login_required
@validate_api_request(['content'])
def create_entry():
    """Create a new journal entry with sentiment analysis"""
    data = request.get_json()
    content = data['content'].strip()
    
    # Validate content
    is_valid, message = validate_journal_content(content)
    if not is_valid:
        return jsonify({'error': message}), 400
    
    # Sanitize content
    sanitized_content = sanitize_input(content)
    
    # Check if user has reached free plan limit
    user = User.query.get(session['user_id'])
    if user.plan_type.value == 'free':
        # Check entries in last 7 days
        seven_days_ago = datetime.utcnow() - timedelta(days=7)
        recent_entries = JournalEntry.query.filter(
            JournalEntry.user_id == user.id,
            JournalEntry.created_at >= seven_days_ago
        ).count()
        
        if recent_entries >= current_app.config['JOURNAL_FREE_DAYS_LIMIT']:
            return jsonify({
                'error': 'Free plan limit reached. Upgrade to Pro for unlimited entries.',
                'upgrade_required': True
            }), 403
    
    try:
        # Analyze sentiment
        sentiment_result = sentiment_analyzer.analyze_sentiment(sanitized_content)
        
        # Create journal entry
        entry = JournalEntry(
            user_id=session['user_id'],
            content=sanitized_content,
            sentiment_score=sentiment_result['score'],
            sentiment_label=sentiment_result['sentiment'],
            confidence_score=sentiment_result['confidence']
        )
        
        db.session.add(entry)
        db.session.commit()
        
        response_data = entry.to_dict()
        response_data['sentiment_feedback'] = sentiment_result['friendly_message']
        
        return jsonify({
            'message': 'Journal entry created successfully',
            'entry': response_data,
            'sentiment_analysis': sentiment_result
        }), 201
        
    except Exception as e:
        db.session.rollback()
        current_app.logger.error(f"Error creating journal entry: {str(e)}")
        return jsonify({'error': 'Failed to create journal entry'}), 500

@journal_bp.route('/entries', methods=['GET'])
@login_required
def get_entries():
    """Get user's journal entries with optional filtering"""
    # Query parameters
    page = request.args.get('page', 1, type=int)
    per_page = min(request.args.get('per_page', 10, type=int), 50)
    days = request.args.get('days', type=int)
    sentiment = request.args.get('sentiment', type=str)
    
    # Base query
    query = JournalEntry.query.filter_by(user_id=session['user_id'])
    
    # Apply filters
    if days:
        start_date = datetime.utcnow() - timedelta(days=days)
        query = query.filter(JournalEntry.created_at >= start_date)
    
    if sentiment and sentiment.upper() in ['POSITIVE', 'NEGATIVE', 'NEUTRAL']:
        query = query.filter(JournalEntry.sentiment_label == sentiment.upper())
    
    # Order by creation date (newest first)
    query = query.order_by(JournalEntry.created_at.desc())
    
    # Check plan limitations for free users
    user = User.query.get(session['user_id'])
    if user.plan_type.value == 'free' and not days:
        # Limit free users to last 7 days
        seven_days_ago = datetime.utcnow() - timedelta(days=7)
        query = query.filter(JournalEntry.created_at >= seven_days_ago)
    
    # Paginate
    pagination = query.paginate(
        page=page, 
        per_page=per_page, 
        error_out=False
    )
    
    entries = [entry.to_dict() for entry in pagination.items]
    
    return jsonify({
        'entries': entries,
        'pagination': {
            'page': page,
            'per_page': per_page,
            'total': pagination.total,
            'pages': pagination.pages,
            'has_next': pagination.has_next,
            'has_prev': pagination.has_prev
        }
    })

@journal_bp.route('/entries/<int:entry_id>', methods=['GET'])
@login_required
def get_entry(entry_id):
    """Get a specific journal entry"""
    entry = JournalEntry.query.filter_by(
        id=entry_id, 
        user_id=session['user_id']
    ).first()
    
    if not entry:
        return jsonify({'error': 'Journal entry not found'}), 404
    
    return jsonify({'entry': entry.to_dict()})

@journal_bp.route('/entries/<int:entry_id>', methods=['PUT'])
@login_required
@validate_api_request(['content'])
def update_entry(entry_id):
    """Update a journal entry"""
    entry = JournalEntry.query.filter_by(
        id=entry_id, 
        user_id=session['user_id']
    ).first()
    
    if not entry:
        return jsonify({'error': 'Journal entry not found'}), 404
    
    data = request.get_json()
    content = data['content'].strip()
    
    # Validate content
    is_valid, message = validate_journal_content(content)
    if not is_valid:
        return jsonify({'error': message}), 400
    
    # Sanitize content
    sanitized_content = sanitize_input(content)
    
    try:
        # Re-analyze sentiment for updated content
        sentiment_result = sentiment_analyzer.analyze_sentiment(sanitized_content)
        
        # Update entry
        entry.content = sanitized_content
        entry.sentiment_score = sentiment_result['score']
        entry.sentiment_label = sentiment_result['sentiment']
        entry.confidence_score = sentiment_result['confidence']
        entry.updated_at = datetime.utcnow()
        
        db.session.commit()
        
        response_data = entry.to_dict()
        response_data['sentiment_feedback'] = sentiment_result['friendly_message']
        
        return jsonify({
            'message': 'Journal entry updated successfully',
            'entry': response_data,
            'sentiment_analysis': sentiment_result
        })
        
    except Exception as e:
        db.session.rollback()
        current_app.logger.error(f"Error updating journal entry: {str(e)}")
        return jsonify({'error': 'Failed to update journal entry'}), 500

@journal_bp.route('/entries/<int:entry_id>', methods=['DELETE'])
@login_required
def delete_entry(entry_id):
    """Delete a journal entry"""
    entry = JournalEntry.query.filter_by(
        id=entry_id, 
        user_id=session['user_id']
    ).first()
    
    if not entry:
        return jsonify({'error': 'Journal entry not found'}), 404
    
    try:
        db.session.delete(entry)
        db.session.commit()
        
        return jsonify({'message': 'Journal entry deleted successfully'})
        
    except Exception as e:
        db.session.rollback()
        current_app.logger.error(f"Error deleting journal entry: {str(e)}")
        return jsonify({'error': 'Failed to delete journal entry'}), 500

@journal_bp.route('/mood-trends', methods=['GET'])
@login_required
def get_mood_trends():
    """Get mood trends data for charts"""
    days = request.args.get('days', 30, type=int)
    start_date = datetime.utcnow() - timedelta(days=days)
    
    # Check plan limitations
    user = User.query.get(session['user_id'])
    if user.plan_type.value == 'free':
        # Limit free users to last 7 days
        days = min(days, 7)
        start_date = datetime.utcnow() - timedelta(days=7)
    
    # Get entries for the period
    entries = JournalEntry.query.filter(
        JournalEntry.user_id == session['user_id'],
        JournalEntry.created_at >= start_date
    ).order_by(JournalEntry.created_at.asc()).all()
    
    # Group by date and sentiment
    mood_data = {}
    sentiment_counts = {'POSITIVE': 0, 'NEGATIVE': 0, 'NEUTRAL': 0}
    
    for entry in entries:
        date_str = entry.created_at.strftime('%Y-%m-%d')
        if date_str not in mood_data:
            mood_data[date_str] = {
                'date': date_str,
                'entries': 0,
                'avg_sentiment': 0,
                'dominant_mood': 'NEUTRAL'
            }
        
        mood_data[date_str]['entries'] += 1
        mood_data[date_str]['avg_sentiment'] += float(entry.sentiment_score or 0)
        
        # Count sentiments
        if entry.sentiment_label in sentiment_counts:
            sentiment_counts[entry.sentiment_label] += 1
    
    # Calculate averages and determine dominant mood
    chart_data = []
    for date_data in mood_data.values():
        if date_data['entries'] > 0:
            date_data['avg_sentiment'] = round(date_data['avg_sentiment'] / date_data['entries'], 2)
            
            # Determine dominant mood based on average sentiment
            if date_data['avg_sentiment'] > 0.3:
                date_data['dominant_mood'] = 'POSITIVE'
            elif date_data['avg_sentiment'] < -0.3:
                date_data['dominant_mood'] = 'NEGATIVE'
            else:
                date_data['dominant_mood'] = 'NEUTRAL'
        
        chart_data.append(date_data)
    
    # Sort by date
    chart_data.sort(key=lambda x: x['date'])
    
    return jsonify({
        'mood_trends': chart_data,
        'sentiment_distribution': sentiment_counts,
        'total_entries': len(entries),
        'period_days': days,
        'plan_limited': user.plan_type.value == 'free' and days > 7
    })
