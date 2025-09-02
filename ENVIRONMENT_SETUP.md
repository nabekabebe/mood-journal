# 🔐 Environment Variables Setup

## 🚨 **SECURITY FIRST**

Your API keys are now properly secured using environment variables and will NOT be committed to Git!

---

## 📝 **Setup Instructions**

### 1. Copy the Environment Template

```bash
cp env.example .env
```

### 2. Edit Your .env File

Open `.env` in your editor and update these values:

```bash
# Required: Your Hugging Face API Key
HUGGINGFACE_API_KEY=your-actual-huggingface-api-key-here

# Optional: IntaSend Keys (for real payments)
INTASEND_PUBLISHABLE_KEY=your-intasend-publishable-key
INTASEND_SECRET_KEY=your-intasend-secret-key
```

### 3. Get Your API Keys

#### 🤖 **Hugging Face API Key** (Required for AI)

1. Go to https://huggingface.co/settings/tokens
2. Click "New token"
3. Name it "Mood Journal"
4. Select "Read" permissions
5. Copy the token (starts with `hf_`)
6. Paste it in your `.env` file

#### 💳 **IntaSend Keys** (Optional - for real payments)

1. Go to https://intasend.com/dashboard/
2. Navigate to API Keys section
3. Copy your Publishable and Secret keys
4. Paste them in your `.env` file

---

## ✅ **Verification**

### Test Your Setup

```bash
# Activate virtual environment
source .venv/bin/activate

# Test environment loading
python -c "
import os
from dotenv import load_dotenv
load_dotenv()
print('Hugging Face API Key:', 'SET' if os.getenv('HUGGINGFACE_API_KEY') else 'MISSING')
print('Config loaded successfully!')
"
```

### Test AI Integration

```bash
# Run the application
python backend/app.py

# Visit: http://localhost:5001
# Try creating a journal entry to test AI analysis
```

---

## 🔒 **Security Features**

### ✅ **What's Protected**

- ✅ **API Keys**: Never stored in code
- ✅ **Git Ignore**: `.env` file is git-ignored
- ✅ **GitHub Protection**: Push protection prevents accidental commits
- ✅ **Local Only**: Environment variables stay on your machine

### ❌ **What NOT to Do**

- ❌ Don't commit `.env` files
- ❌ Don't share API keys in chat/email
- ❌ Don't hardcode keys in source code
- ❌ Don't push environment files to public repos

---

## 🚀 **Production Deployment**

### Environment Variables for Production

When deploying to cloud platforms, set these environment variables:

```bash
FLASK_SECRET_KEY=your-production-secret-key
FLASK_ENV=production
DATABASE_URL=your-production-database-url
HUGGINGFACE_API_KEY=your-api-key
INTASEND_PUBLISHABLE_KEY=your-publishable-key
INTASEND_SECRET_KEY=your-secret-key
INTASEND_TEST_MODE=false
```

### Cloud Platform Examples

#### **Heroku**

```bash
heroku config:set HUGGINGFACE_API_KEY=your-key
heroku config:set FLASK_SECRET_KEY=your-secret
```

#### **Railway**

```bash
railway variables set HUGGINGFACE_API_KEY=your-key
```

#### **Vercel**

Add environment variables in the Vercel dashboard.

---

## 🛠️ **Troubleshooting**

### Problem: "HUGGINGFACE_API_KEY not found"

**Solution**:

1. Check if `.env` file exists: `ls -la .env`
2. Verify the key is set: `grep HUGGINGFACE .env`
3. Restart the application after changes

### Problem: "AI API calls failing"

**Solution**:

1. Verify your API key at https://huggingface.co/settings/tokens
2. Check if the key has correct permissions
3. Ensure you're not hitting rate limits

### Problem: ".env file not loading"

**Solution**:

1. Check if `python-dotenv` is installed: `pip list | grep dotenv`
2. Verify the `.env` file is in the project root
3. Check file permissions: `ls -la .env`

---

## 📋 **Current Status**

✅ **Environment Variables Configured**  
✅ **API Keys Secured**  
✅ **Git Protection Active**  
✅ **Production Ready**

Your Mood Journal application now follows security best practices with properly managed environment variables! 🔐
