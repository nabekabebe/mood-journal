from flask import Blueprint, request, jsonify, session
from models import db, User
from utils.security import (
    hash_password, check_password, validate_email, 
    validate_username, validate_password, validate_api_request
)

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['POST'])
@validate_api_request(['username', 'email', 'password'])
def register():
    """Register a new user"""
    data = request.get_json()
    
    username = data['username'].strip()
    email = data['email'].strip().lower()
    password = data['password']
    
    # Validate input
    if not validate_username(username):
        return jsonify({
            'error': 'Username must be 3-50 characters long and contain only letters, numbers, and underscores'
        }), 400
    
    if not validate_email(email):
        return jsonify({'error': 'Invalid email format'}), 400
    
    if not validate_password(password):
        return jsonify({
            'error': 'Password must be at least 8 characters long and contain at least one letter and one number'
        }), 400
    
    # Check if user already exists
    if User.query.filter_by(username=username).first():
        return jsonify({'error': 'Username already exists'}), 409
    
    if User.query.filter_by(email=email).first():
        return jsonify({'error': 'Email already registered'}), 409
    
    try:
        # Create new user
        password_hash = hash_password(password)
        new_user = User(
            username=username,
            email=email,
            password_hash=password_hash
        )
        
        db.session.add(new_user)
        db.session.commit()
        
        # Log user in
        session['user_id'] = new_user.id
        session['username'] = new_user.username
        session['plan_type'] = new_user.plan_type.value
        
        return jsonify({
            'message': 'Registration successful',
            'user': new_user.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': 'Registration failed. Please try again.'}), 500

@auth_bp.route('/login', methods=['POST'])
@validate_api_request(['username', 'password'])
def login():
    """Login user"""
    data = request.get_json()
    
    username = data['username'].strip()
    password = data['password']
    
    # Find user by username or email
    user = User.query.filter(
        (User.username == username) | (User.email == username)
    ).first()
    
    if not user or not check_password(user.password_hash, password):
        return jsonify({'error': 'Invalid username/email or password'}), 401
    
    # Create session
    session['user_id'] = user.id
    session['username'] = user.username
    session['plan_type'] = user.plan_type.value
    
    return jsonify({
        'message': 'Login successful',
        'user': user.to_dict()
    })

@auth_bp.route('/logout', methods=['POST'])
def logout():
    """Logout user"""
    session.clear()
    return jsonify({'message': 'Logout successful'})

@auth_bp.route('/me', methods=['GET'])
def get_current_user():
    """Get current user information"""
    if 'user_id' not in session:
        return jsonify({'error': 'Not authenticated'}), 401
    
    user = User.query.get(session['user_id'])
    if not user:
        session.clear()
        return jsonify({'error': 'User not found'}), 404
    
    return jsonify({
        'user': user.to_dict(),
        'authenticated': True
    })

@auth_bp.route('/change-password', methods=['POST'])
@validate_api_request(['current_password', 'new_password'])
def change_password():
    """Change user password"""
    if 'user_id' not in session:
        return jsonify({'error': 'Authentication required'}), 401
    
    data = request.get_json()
    current_password = data['current_password']
    new_password = data['new_password']
    
    user = User.query.get(session['user_id'])
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    # Verify current password
    if not check_password(user.password_hash, current_password):
        return jsonify({'error': 'Current password is incorrect'}), 400
    
    # Validate new password
    if not validate_password(new_password):
        return jsonify({
            'error': 'New password must be at least 8 characters long and contain at least one letter and one number'
        }), 400
    
    try:
        # Update password
        user.password_hash = hash_password(new_password)
        db.session.commit()
        
        return jsonify({'message': 'Password changed successfully'})
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': 'Failed to change password'}), 500
