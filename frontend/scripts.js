// Mood Journal - Frontend JavaScript

// Global state
let currentUser = null;
let currentPage = 1;
let moodChart = null;
let sentimentChart = null;

// API Base URL
const API_BASE = '/api';

// DOM Elements
const loadingOverlay = document.getElementById('loading-overlay');
const notificationsContainer = document.getElementById('notifications');

// Utility Functions
function showLoading() {
    if (loadingOverlay) {
        loadingOverlay.classList.add('active');
    }
}

function hideLoading() {
    if (loadingOverlay) {
        loadingOverlay.classList.remove('active');
    }
}

function showNotification(message, type = 'info', duration = 5000) {
    if (!notificationsContainer) return;
    
    const notification = document.createElement('div');
    notification.className = `notification ${type}`;
    notification.innerHTML = `
        <div class="notification-content">
            <p>${message}</p>
        </div>
    `;
    
    notificationsContainer.appendChild(notification);
    
    // Auto remove after duration
    setTimeout(() => {
        notification.remove();
    }, duration);
}

function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'long',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    });
}

function truncateText(text, maxLength = 150) {
    if (text.length <= maxLength) return text;
    return text.substring(0, maxLength) + '...';
}

// API Helper Functions
async function apiRequest(endpoint, options = {}) {
    const url = `${API_BASE}${endpoint}`;
    const defaultOptions = {
        headers: {
            'Content-Type': 'application/json',
        },
        credentials: 'include' // Include cookies for session management
    };
    
    const finalOptions = { ...defaultOptions, ...options };
    
    try {
        const response = await fetch(url, finalOptions);
        const data = await response.json();
        
        if (!response.ok) {
            throw new Error(data.error || `HTTP error! status: ${response.status}`);
        }
        
        return data;
    } catch (error) {
        console.error('API Request Error:', error);
        throw error;
    }
}

// Page Navigation
function showPage(pageId) {
    // Hide all pages
    document.querySelectorAll('.page').forEach(page => {
        page.classList.remove('active');
    });
    
    // Show target page
    const targetPage = document.getElementById(pageId);
    if (targetPage) {
        targetPage.classList.add('active');
    }
}

function showLanding() {
    showPage('landing-page');
}

function showLogin() {
    showPage('login-page');
    document.getElementById('login-username').focus();
}

function showRegister() {
    showPage('register-page');
    document.getElementById('register-username').focus();
}

function goToDashboard() {
    window.location.href = '/dashboard.html';
}

// Authentication Functions
async function register(formData) {
    showLoading();
    try {
        const response = await apiRequest('/auth/register', {
            method: 'POST',
            body: JSON.stringify(formData)
        });
        
        showNotification('Account created successfully! Welcome to Mood Journal!', 'success');
        currentUser = response.user;
        
        setTimeout(() => {
            goToDashboard();
        }, 1000);
        
    } catch (error) {
        showNotification(error.message, 'error');
    } finally {
        hideLoading();
    }
}

async function login(formData) {
    showLoading();
    try {
        const response = await apiRequest('/auth/login', {
            method: 'POST',
            body: JSON.stringify(formData)
        });
        
        showNotification(`Welcome back, ${response.user.username}!`, 'success');
        currentUser = response.user;
        
        setTimeout(() => {
            goToDashboard();
        }, 1000);
        
    } catch (error) {
        showNotification(error.message, 'error');
    } finally {
        hideLoading();
    }
}

async function logout() {
    showLoading();
    try {
        await apiRequest('/auth/logout', {
            method: 'POST'
        });
        
        currentUser = null;
        showNotification('Logged out successfully', 'info');
        
        setTimeout(() => {
            window.location.href = '/';
        }, 1000);
        
    } catch (error) {
        showNotification('Logout failed', 'error');
    } finally {
        hideLoading();
    }
}

async function checkAuthStatus() {
    try {
        const response = await apiRequest('/auth/me');
        currentUser = response.user;
        return true;
    } catch (error) {
        currentUser = null;
        return false;
    }
}

// Demo Functions
function fillDemoLogin() {
    document.getElementById('login-username').value = 'demo_user';
    document.getElementById('login-password').value = 'password123';
}

// Journal Functions
async function createJournalEntry(content) {
    showLoading();
    try {
        const response = await apiRequest('/journal/entries', {
            method: 'POST',
            body: JSON.stringify({ content })
        });
        
        displaySentimentFeedback(response.sentiment_analysis);
        showNotification('Journal entry saved successfully!', 'success');
        
        // Clear the form
        document.getElementById('journal-content').value = '';
        updateCharacterCount();
        
        return response.entry;
        
    } catch (error) {
        if (error.message.includes('upgrade')) {
            showNotification('Free plan limit reached. Consider upgrading to Pro!', 'warning');
            switchTab('upgrade');
        } else {
            showNotification(error.message, 'error');
        }
    } finally {
        hideLoading();
    }
}

function displaySentimentFeedback(sentimentData) {
    const feedbackCard = document.getElementById('sentiment-feedback');
    const sentimentIcon = document.getElementById('sentiment-icon');
    const sentimentTitle = document.getElementById('sentiment-title');
    const sentimentMessage = document.getElementById('sentiment-message');
    const confidenceBar = document.getElementById('confidence-bar');
    const confidenceScore = document.getElementById('confidence-score');
    
    if (!feedbackCard) return;
    
    // Set icon based on sentiment
    const icons = {
        'POSITIVE': '🌞',
        'NEGATIVE': '💙',
        'NEUTRAL': '🌿'
    };
    
    sentimentIcon.textContent = icons[sentimentData.sentiment] || '🌿';
    sentimentTitle.textContent = sentimentData.friendly_message.split('!')[0] + '!';
    sentimentMessage.textContent = sentimentData.friendly_message;
    
    // Update confidence bar
    const confidence = Math.round(sentimentData.confidence * 100);
    confidenceBar.style.width = `${confidence}%`;
    confidenceScore.textContent = `${confidence}%`;
    
    // Show the feedback card with animation
    feedbackCard.style.display = 'block';
    feedbackCard.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

async function loadJournalEntries(page = 1, filters = {}) {
    try {
        const params = new URLSearchParams({
            page: page.toString(),
            per_page: '10',
            ...filters
        });
        
        const response = await apiRequest(`/journal/entries?${params}`);
        return response;
        
    } catch (error) {
        showNotification('Failed to load journal entries', 'error');
        return { entries: [], pagination: {} };
    }
}

function renderJournalEntries(entries, replace = false) {
    const entriesList = document.getElementById('entries-list');
    if (!entriesList) return;
    
    if (replace) {
        entriesList.innerHTML = '';
    }
    
    if (entries.length === 0 && replace) {
        entriesList.innerHTML = `
            <div class="empty-state">
                <i class="fas fa-journal-whills" style="font-size: 3rem; color: var(--gray-400); margin-bottom: 1rem;"></i>
                <h4 style="color: var(--gray-600); margin-bottom: 0.5rem;">No Journal Entries Yet</h4>
                <p style="color: var(--gray-500);">Start your emotional wellness journey by writing your first entry!</p>
            </div>
        `;
        return;
    }
    
    entries.forEach(entry => {
        const entryElement = document.createElement('div');
        entryElement.className = 'entry-item';
        
        const sentimentClass = entry.sentiment_label ? entry.sentiment_label.toLowerCase() : 'neutral';
        const sentimentEmoji = {
            'positive': '😊',
            'negative': '😔',
            'neutral': '😐'
        }[sentimentClass] || '😐';
        
        entryElement.innerHTML = `
            <div class="entry-header">
                <span class="entry-date">${formatDate(entry.created_at)}</span>
                <span class="entry-sentiment ${sentimentClass}">
                    ${sentimentEmoji} ${entry.sentiment_label || 'Neutral'}
                </span>
            </div>
            <div class="entry-content">
                ${truncateText(entry.content)}
            </div>
        `;
        
        entriesList.appendChild(entryElement);
    });
}

// Mood Trends Functions
async function loadMoodTrends(days = 7) {
    try {
        const response = await apiRequest(`/journal/mood-trends?days=${days}`);
        return response;
    } catch (error) {
        showNotification('Failed to load mood trends', 'error');
        return { mood_trends: [], sentiment_distribution: {} };
    }
}

function createMoodChart(trendsData) {
    const canvas = document.getElementById('mood-line-chart');
    if (!canvas) return;
    
    const ctx = canvas.getContext('2d');
    
    // Destroy existing chart
    if (moodChart) {
        moodChart.destroy();
    }
    
    const labels = trendsData.map(item => {
        const date = new Date(item.date);
        return date.toLocaleDateString('en-US', { month: 'short', day: 'numeric' });
    });
    
    const sentimentScores = trendsData.map(item => item.avg_sentiment);
    
    moodChart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: labels,
            datasets: [{
                label: 'Mood Score',
                data: sentimentScores,
                borderColor: '#6366f1',
                backgroundColor: 'rgba(99, 102, 241, 0.1)',
                borderWidth: 3,
                fill: true,
                tension: 0.4,
                pointBackgroundColor: '#6366f1',
                pointBorderColor: '#fff',
                pointBorderWidth: 2,
                pointRadius: 6
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: false
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    min: -1,
                    max: 1,
                    grid: {
                        color: 'rgba(0, 0, 0, 0.05)'
                    },
                    ticks: {
                        callback: function(value) {
                            if (value > 0.3) return 'Positive';
                            if (value < -0.3) return 'Negative';
                            return 'Neutral';
                        }
                    }
                },
                x: {
                    grid: {
                        color: 'rgba(0, 0, 0, 0.05)'
                    }
                }
            }
        }
    });
}

function createSentimentChart(sentimentData) {
    const canvas = document.getElementById('sentiment-pie-chart');
    if (!canvas) return;
    
    const ctx = canvas.getContext('2d');
    
    // Destroy existing chart
    if (sentimentChart) {
        sentimentChart.destroy();
    }
    
    const data = [
        sentimentData.POSITIVE || 0,
        sentimentData.NEUTRAL || 0,
        sentimentData.NEGATIVE || 0
    ];
    
    sentimentChart = new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: ['Positive', 'Neutral', 'Negative'],
            datasets: [{
                data: data,
                backgroundColor: [
                    '#10b981',
                    '#6b7280',
                    '#ef4444'
                ],
                borderWidth: 0
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    position: 'bottom',
                    labels: {
                        padding: 20,
                        usePointStyle: true
                    }
                }
            }
        }
    });
}

function updateTrendStats(trendsData, totalEntries) {
    const totalEntriesEl = document.getElementById('total-entries');
    const avgMoodEl = document.getElementById('avg-mood');
    const bestDayEl = document.getElementById('best-day');
    
    if (totalEntriesEl) totalEntriesEl.textContent = totalEntries;
    
    if (avgMoodEl && trendsData.length > 0) {
        const avgMood = trendsData.reduce((sum, item) => sum + item.avg_sentiment, 0) / trendsData.length;
        avgMoodEl.textContent = avgMood.toFixed(1);
    }
    
    if (bestDayEl && trendsData.length > 0) {
        const bestDay = trendsData.reduce((best, item) => 
            item.avg_sentiment > best.avg_sentiment ? item : best
        );
        const date = new Date(bestDay.date);
        bestDayEl.textContent = date.toLocaleDateString('en-US', { month: 'short', day: 'numeric' });
    }
}

// Payment Functions
async function initiateUpgrade() {
    showLoading();
    try {
        const response = await apiRequest('/payment/initiate-upgrade', {
            method: 'POST'
        });
        
        // Open payment URL
        window.open(response.payment_url, '_blank');
        
        showNotification('Payment window opened. Complete the payment to upgrade.', 'info');
        
    } catch (error) {
        showNotification(error.message, 'error');
    } finally {
        hideLoading();
    }
}

async function completeDemoPayment(transactionId) {
    try {
        const response = await apiRequest('/payment/demo-complete', {
            method: 'POST',
            body: JSON.stringify({ transaction_id: transactionId })
        });
        
        currentUser = response.user;
        updateUserDisplay();
        showNotification('Upgraded to Pro successfully!', 'success');
        
    } catch (error) {
        showNotification(error.message, 'error');
    }
}

// Dashboard Functions
function switchTab(tabName) {
    // Update navigation
    document.querySelectorAll('.nav-item').forEach(item => {
        item.classList.remove('active');
    });
    
    document.querySelector(`[data-tab="${tabName}"]`).classList.add('active');
    
    // Update content
    document.querySelectorAll('.tab-content').forEach(content => {
        content.classList.remove('active');
    });
    
    document.getElementById(`tab-${tabName}`).classList.add('active');
    
    // Update page title
    const titles = {
        'journal': 'Journal Entry',
        'trends': 'Mood Trends',
        'history': 'Entry History',
        'upgrade': 'Upgrade to Pro'
    };
    
    document.getElementById('page-title').textContent = titles[tabName] || 'Dashboard';
    
    // Load tab-specific data
    loadTabData(tabName);
}

async function loadTabData(tabName) {
    switch (tabName) {
        case 'trends':
            await loadTrendsData();
            break;
        case 'history':
            await loadHistoryData();
            break;
    }
}

async function loadTrendsData() {
    const period = document.getElementById('trend-period')?.value || '7';
    const trendsData = await loadMoodTrends(parseInt(period));
    
    if (trendsData.mood_trends) {
        createMoodChart(trendsData.mood_trends);
        createSentimentChart(trendsData.sentiment_distribution);
        updateTrendStats(trendsData.mood_trends, trendsData.total_entries);
    }
}

async function loadHistoryData() {
    const filter = document.getElementById('history-filter')?.value || '';
    const filters = filter ? { sentiment: filter } : {};
    
    const response = await loadJournalEntries(1, filters);
    renderJournalEntries(response.entries, true);
    
    // Update load more button
    const loadMoreBtn = document.getElementById('load-more-btn');
    const loadMoreContainer = document.getElementById('load-more-container');
    
    if (loadMoreContainer) {
        if (response.pagination.has_next) {
            loadMoreContainer.style.display = 'block';
            currentPage = 1;
        } else {
            loadMoreContainer.style.display = 'none';
        }
    }
}

function updateUserDisplay() {
    if (!currentUser) return;
    
    const usernameEl = document.getElementById('sidebar-username');
    const planEl = document.getElementById('sidebar-plan');
    
    if (usernameEl) usernameEl.textContent = currentUser.username;
    if (planEl) planEl.textContent = `${currentUser.plan_type.charAt(0).toUpperCase() + currentUser.plan_type.slice(1)} Plan`;
    
    // Update upgrade tab visibility
    const upgradeTab = document.querySelector('[data-tab="upgrade"]');
    if (upgradeTab && currentUser.plan_type === 'pro') {
        upgradeTab.style.display = 'none';
    }
}

function updateCharacterCount() {
    const textarea = document.getElementById('journal-content');
    const counter = document.getElementById('char-count');
    
    if (textarea && counter) {
        counter.textContent = textarea.value.length;
        
        // Change color based on character count
        if (textarea.value.length > 4500) {
            counter.style.color = 'var(--error-500)';
        } else if (textarea.value.length > 4000) {
            counter.style.color = 'var(--warning-500)';
        } else {
            counter.style.color = 'var(--gray-500)';
        }
    }
}

// Event Listeners
document.addEventListener('DOMContentLoaded', function() {
    // Authentication forms
    const loginForm = document.getElementById('login-form');
    if (loginForm) {
        loginForm.addEventListener('submit', function(e) {
            e.preventDefault();
            const formData = new FormData(this);
            login(Object.fromEntries(formData));
        });
    }
    
    const registerForm = document.getElementById('register-form');
    if (registerForm) {
        registerForm.addEventListener('submit', function(e) {
            e.preventDefault();
            const formData = new FormData(this);
            register(Object.fromEntries(formData));
        });
    }
    
    // Character counter for journal
    const journalTextarea = document.getElementById('journal-content');
    if (journalTextarea) {
        journalTextarea.addEventListener('input', updateCharacterCount);
    }
    
    // Journal form
    const journalForm = document.getElementById('journal-form');
    if (journalForm) {
        journalForm.addEventListener('submit', function(e) {
            e.preventDefault();
            const content = document.getElementById('journal-content').value.trim();
            if (content) {
                createJournalEntry(content);
            }
        });
    }
    
    // Navigation tabs
    document.querySelectorAll('.nav-item').forEach(item => {
        item.addEventListener('click', function(e) {
            e.preventDefault();
            const tabName = this.getAttribute('data-tab');
            if (tabName) {
                switchTab(tabName);
            }
        });
    });
    
    // Trend period selector
    const trendPeriod = document.getElementById('trend-period');
    if (trendPeriod) {
        trendPeriod.addEventListener('change', loadTrendsData);
    }
    
    // History filter
    const historyFilter = document.getElementById('history-filter');
    if (historyFilter) {
        historyFilter.addEventListener('change', loadHistoryData);
    }
    
    // Load more entries
    const loadMoreBtn = document.getElementById('load-more-btn');
    if (loadMoreBtn) {
        loadMoreBtn.addEventListener('click', async function() {
            const filter = document.getElementById('history-filter')?.value || '';
            const filters = filter ? { sentiment: filter } : {};
            
            currentPage++;
            const response = await loadJournalEntries(currentPage, filters);
            renderJournalEntries(response.entries, false);
            
            if (!response.pagination.has_next) {
                this.parentElement.style.display = 'none';
            }
        });
    }
    
    // Upgrade button
    const upgradeBtn = document.getElementById('upgrade-btn');
    if (upgradeBtn) {
        upgradeBtn.addEventListener('click', initiateUpgrade);
    }
});

// Dashboard initialization
async function initializeDashboard() {
    // Check if user is authenticated
    const isAuthenticated = await checkAuthStatus();
    
    if (!isAuthenticated) {
        window.location.href = '/';
        return;
    }
    
    // Update user display
    updateUserDisplay();
    
    // Initialize default tab
    switchTab('journal');
    
    // Set up character counter
    updateCharacterCount();
    
    // Check for payment success
    const urlParams = new URLSearchParams(window.location.search);
    if (urlParams.get('payment') === 'success') {
        showNotification('Payment completed! Welcome to Pro!', 'success');
        setTimeout(() => {
            window.history.replaceState({}, document.title, '/dashboard.html');
        }, 2000);
    }
}

// Export functions for global access
window.showLanding = showLanding;
window.showLogin = showLogin;
window.showRegister = showRegister;
window.fillDemoLogin = fillDemoLogin;
window.logout = logout;
window.initializeDashboard = initializeDashboard;
