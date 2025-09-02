from flask import Blueprint, request, jsonify, session, current_app
import uuid
import hashlib
import hmac
from models import db, User, PaymentTransaction, PlanType, PaymentStatus
from utils.security import login_required, validate_api_request

payment_bp = Blueprint('payment', __name__)

@payment_bp.route('/initiate-upgrade', methods=['POST'])
@login_required
def initiate_upgrade():
    """Initiate Pro plan upgrade payment"""
    user = User.query.get(session['user_id'])
    
    if user.plan_type == PlanType.PRO:
        return jsonify({'error': 'User already has Pro plan'}), 400
    
    try:
        # Generate unique transaction ID
        transaction_id = f"mood_journal_{uuid.uuid4().hex[:16]}"
        
        # Create payment transaction record
        transaction = PaymentTransaction(
            user_id=user.id,
            transaction_id=transaction_id,
            amount=current_app.config['PRO_PLAN_PRICE'],
            currency='KES',
            plan_type='pro',
            status=PaymentStatus.PENDING
        )
        
        db.session.add(transaction)
        db.session.commit()
        
        # Prepare IntaSend payment data
        payment_data = {
            'transaction_id': transaction_id,
            'amount': float(transaction.amount),
            'currency': transaction.currency,
            'description': 'Mood Journal Pro Plan Upgrade',
            'customer': {
                'email': user.email,
                'name': user.username
            },
            'callback_url': request.url_root + 'api/payment/callback',
            'redirect_url': request.url_root + 'dashboard.html?payment=success'
        }
        
        if current_app.config['INTASEND_TEST_MODE']:
            # For demo/test mode, return mock payment URL
            payment_url = f"{request.url_root}payment-demo.html?transaction_id={transaction_id}"
        else:
            # In production, this would call IntaSend API
            payment_url = f"https://payment.intasend.com/pay/{transaction_id}"
        
        return jsonify({
            'message': 'Payment initiated successfully',
            'payment_url': payment_url,
            'transaction_id': transaction_id,
            'amount': float(transaction.amount),
            'currency': transaction.currency
        })
        
    except Exception as e:
        db.session.rollback()
        current_app.logger.error(f"Error initiating payment: {str(e)}")
        return jsonify({'error': 'Failed to initiate payment'}), 500

@payment_bp.route('/callback', methods=['POST'])
def payment_callback():
    """Handle IntaSend payment callback"""
    try:
        # In production, verify the callback signature
        data = request.get_json() or request.form.to_dict()
        
        transaction_id = data.get('invoice_id') or data.get('transaction_id')
        status = data.get('state', '').lower()
        
        if not transaction_id:
            return jsonify({'error': 'Missing transaction ID'}), 400
        
        # Find transaction
        transaction = PaymentTransaction.query.filter_by(
            transaction_id=transaction_id
        ).first()
        
        if not transaction:
            return jsonify({'error': 'Transaction not found'}), 404
        
        # Update transaction status based on callback
        if status == 'complete' or status == 'completed':
            transaction.status = PaymentStatus.COMPLETED
            
            # Upgrade user to Pro plan
            user = User.query.get(transaction.user_id)
            user.plan_type = PlanType.PRO
            
        elif status == 'failed':
            transaction.status = PaymentStatus.FAILED
        elif status == 'cancelled':
            transaction.status = PaymentStatus.CANCELLED
        
        db.session.commit()
        
        return jsonify({
            'message': 'Payment callback processed',
            'status': transaction.status.value
        })
        
    except Exception as e:
        db.session.rollback()
        current_app.logger.error(f"Error processing payment callback: {str(e)}")
        return jsonify({'error': 'Failed to process callback'}), 500

@payment_bp.route('/demo-complete', methods=['POST'])
@login_required
@validate_api_request(['transaction_id'])
def demo_complete_payment():
    """Complete payment for demo purposes"""
    data = request.get_json()
    transaction_id = data['transaction_id']
    
    transaction = PaymentTransaction.query.filter_by(
        transaction_id=transaction_id,
        user_id=session['user_id']
    ).first()
    
    if not transaction:
        return jsonify({'error': 'Transaction not found'}), 404
    
    if transaction.status != PaymentStatus.PENDING:
        return jsonify({'error': 'Transaction already processed'}), 400
    
    try:
        # Complete the transaction
        transaction.status = PaymentStatus.COMPLETED
        
        # Upgrade user to Pro plan
        user = User.query.get(session['user_id'])
        user.plan_type = PlanType.PRO
        session['plan_type'] = 'pro'
        
        db.session.commit()
        
        return jsonify({
            'message': 'Payment completed successfully',
            'user': user.to_dict()
        })
        
    except Exception as e:
        db.session.rollback()
        current_app.logger.error(f"Error completing demo payment: {str(e)}")
        return jsonify({'error': 'Failed to complete payment'}), 500

@payment_bp.route('/status/<transaction_id>', methods=['GET'])
@login_required
def get_payment_status(transaction_id):
    """Get payment transaction status"""
    transaction = PaymentTransaction.query.filter_by(
        transaction_id=transaction_id,
        user_id=session['user_id']
    ).first()
    
    if not transaction:
        return jsonify({'error': 'Transaction not found'}), 404
    
    return jsonify({
        'transaction': transaction.to_dict()
    })

@payment_bp.route('/history', methods=['GET'])
@login_required
def get_payment_history():
    """Get user's payment history"""
    transactions = PaymentTransaction.query.filter_by(
        user_id=session['user_id']
    ).order_by(PaymentTransaction.created_at.desc()).all()
    
    return jsonify({
        'transactions': [t.to_dict() for t in transactions]
    })

@payment_bp.route('/plans', methods=['GET'])
def get_plans():
    """Get available subscription plans"""
    plans = {
        'free': {
            'name': 'Free Journaler',
            'price': 0,
            'currency': 'KES',
            'features': [
                '7-day journal history',
                'Basic mood tracking',
                'AI sentiment analysis',
                'Simple mood charts'
            ],
            'limitations': [
                'Limited to 7 days of history',
                'No data export'
            ]
        },
        'pro': {
            'name': 'Pro Journaler',
            'price': current_app.config['PRO_PLAN_PRICE'],
            'currency': 'KES',
            'features': [
                'Unlimited journal history',
                'Advanced mood analytics',
                'AI sentiment analysis',
                'Detailed mood charts',
                'Export to CSV/PDF',
                'Priority support'
            ],
            'limitations': []
        }
    }
    
    return jsonify({'plans': plans})
