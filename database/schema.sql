-- Mood Journal Database Schema
-- Compatible with MySQL/MariaDB

CREATE DATABASE IF NOT EXISTS mood_journal;

USE mood_journal;

-- Users table for authentication
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    plan_type ENUM('free', 'pro') DEFAULT 'free',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Journal entries table
CREATE TABLE journal_entries (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    content TEXT NOT NULL,
    sentiment_score DECIMAL(3, 2) DEFAULT NULL,
    sentiment_label VARCHAR(20) DEFAULT NULL,
    confidence_score DECIMAL(3, 2) DEFAULT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE,
    INDEX idx_user_created (user_id, created_at),
    INDEX idx_sentiment (sentiment_label),
    INDEX idx_created_at (created_at)
);

-- Payment transactions table (for IntaSend integration)
CREATE TABLE payment_transactions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    transaction_id VARCHAR(100) UNIQUE NOT NULL,
    amount DECIMAL(10, 2) NOT NULL,
    currency VARCHAR(3) DEFAULT 'KES',
    status ENUM(
        'pending',
        'completed',
        'failed',
        'cancelled'
    ) DEFAULT 'pending',
    plan_type VARCHAR(20) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE,
    INDEX idx_user_status (user_id, status),
    INDEX idx_transaction_id (transaction_id)
);

-- Insert sample data for testing
INSERT INTO
    users (
        username,
        email,
        password_hash,
        plan_type
    )
VALUES (
        'demo_user',
        'demo@moodjournal.com',
        '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj/7N3CzKWmy',
        'free'
    ),
    (
        'pro_user',
        'pro@moodjournal.com',
        '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj/7N3CzKWmy',
        'pro'
    );
-- Note: Password for both demo accounts is 'password123'

INSERT INTO
    journal_entries (
        user_id,
        content,
        sentiment_score,
        sentiment_label,
        confidence_score
    )
VALUES (
        1,
        'Had an amazing day today! Everything went perfectly and I feel so grateful.',
        0.92,
        'POSITIVE',
        0.95
    ),
    (
        1,
        'Work was challenging but I managed to complete all my tasks. Feeling accomplished.',
        0.75,
        'POSITIVE',
        0.78
    ),
    (
        1,
        'Not feeling great today. Everything seems overwhelming and difficult.',
        -0.68,
        'NEGATIVE',
        0.82
    ),
    (
        2,
        'Beautiful sunset today. Nature always makes me feel peaceful and centered.',
        0.85,
        'POSITIVE',
        0.89
    ),
    (
        2,
        'Regular day at work. Nothing special happened but feeling okay overall.',
        0.12,
        'NEUTRAL',
        0.65
    );