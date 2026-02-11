# BrandCraft Setup Guide

This guide will walk you through setting up BrandCraft from scratch.

## Table of Contents
1. [System Requirements](#system-requirements)
2. [Getting API Keys](#getting-api-keys)
3. [Installation Steps](#installation-steps)
4. [Configuration](#configuration)
5. [Running the Application](#running-the-application)
6. [Troubleshooting](#troubleshooting)

---

## System Requirements

### Hardware
- **RAM:** Minimum 4GB (8GB recommended)
- **Storage:** 500MB free space
- **Internet:** Required for AI API calls

### Software
- **Python:** Version 3.8 or higher
- **pip:** Python package manager (included with Python)
- **Web Browser:** Modern browser (Chrome, Firefox, Safari, Edge)
- **Operating System:** Windows, macOS, or Linux

---

## Getting API Keys

### 1. Hugging Face API Key

BrandCraft uses Hugging Face for IBM Granite and Stable Diffusion XL models.

**Steps:**

1. **Create Account**
   - Visit https://huggingface.co/
   - Click "Sign Up" in the top right
   - Fill in your details and verify your email

2. **Generate API Token**
   - After logging in, click your profile picture → Settings
   - Navigate to "Access Tokens" in the left sidebar
   - Click "New token"
   - Enter a name (e.g., "BrandCraft")
   - Select "read" permission
   - Click "Generate token"

3. **Copy Token**
   - Click the copy button next to your new token
   - Save it securely - you'll need it for configuration

**Note:** The token looks like: `hf_xxxxxxxxxxxxxxxxxxxxxxxxxx`

---

### 2. Groq API Key

BrandCraft uses Groq for fast LLaMA-3.3-70B text generation.

**Steps:**

1. **Create Account**
   - Visit https://console.groq.com/
   - Click "Sign Up"
   - You can use Google, GitHub, or email signup

2. **Generate API Key**
   - After logging in, navigate to "API Keys" section
   - Click "Create API Key"
   - Enter a name (e.g., "BrandCraft")
   - Click "Create"

3. **Copy Key**
   - Copy the API key immediately (it won't be shown again)
   - Save it securely

**Note:** The key looks like: `gsk_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx`

---

## Installation Steps

### For Windows

1. **Download BrandCraft**
   - Extract the BrandCraft folder to a location like `C:\BrandCraft`

2. **Open Command Prompt**
   - Press `Win + R`
   - Type `cmd` and press Enter
   - Navigate to BrandCraft folder:
     ```cmd
     cd C:\BrandCraft\backend
     ```

3. **Check Python Installation**
   ```cmd
   python --version
   ```
   Should show Python 3.8 or higher. If not installed:
   - Download from https://www.python.org/downloads/
   - During installation, check "Add Python to PATH"

4. **Create Virtual Environment**
   ```cmd
   python -m venv venv
   ```

5. **Activate Virtual Environment**
   ```cmd
   venv\Scripts\activate
   ```
   You should see `(venv)` before your command prompt

6. **Install Dependencies**
   ```cmd
   pip install -r requirements.txt
   ```
   This may take 2-5 minutes

---

### For macOS/Linux

1. **Download BrandCraft**
   - Extract to a location like `/home/username/BrandCraft`

2. **Open Terminal**
   - Navigate to BrandCraft folder:
     ```bash
     cd ~/BrandCraft/backend
     ```

3. **Check Python Installation**
   ```bash
   python3 --version
   ```
   Should show Python 3.8 or higher. If not installed:
   - macOS: Install from https://www.python.org/downloads/
   - Linux: `sudo apt-get install python3 python3-pip`

4. **Create Virtual Environment**
   ```bash
   python3 -m venv venv
   ```

5. **Activate Virtual Environment**
   ```bash
   source venv/bin/activate
   ```
   You should see `(venv)` before your prompt

6. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

---

## Configuration

### 1. Copy Environment Template

**Windows:**
```cmd
copy .env.example .env
```

**macOS/Linux:**
```bash
cp .env.example .env
```

### 2. Edit .env File

Open the `.env` file in a text editor (Notepad, VSCode, etc.)

**Required Configuration:**

```env
# API Keys (REQUIRED)
HF_API_KEY=hf_your_actual_huggingface_token_here
GROQ_API_KEY=gsk_your_actual_groq_api_key_here

# Admin Email (REQUIRED)
# The first user to register with this email becomes admin
ADMIN_EMAIL=admin@brandcraft.com

# JWT Secret (REQUIRED)
# Generate with: openssl rand -hex 32
# Or use any random 64-character string
SECRET_KEY=generate_a_random_secret_key_here_use_openssl_or_random_string
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Database (default is fine for local development)
DATABASE_URL=sqlite+aiosqlite:///./brandcraft.db

# Application URLs (default is fine for local development)
FRONTEND_URL=http://localhost:8000
BACKEND_URL=http://localhost:8000
```

### 3. Generate Secret Key

**Option 1: Using OpenSSL (recommended)**

**Windows:**
```cmd
openssl rand -hex 32
```

**macOS/Linux:**
```bash
openssl rand -hex 32
```

Copy the output and paste it as your `SECRET_KEY`

**Option 2: Using Python**
```cmd
python -c "import secrets; print(secrets.token_hex(32))"
```

**Option 3: Manual**
Use any random 64-character string (mix of letters and numbers)

### 4. Set Admin Email

Change `ADMIN_EMAIL` to your preferred admin email address. The first user who registers with this email will have admin privileges.

### 5. Save the File

Save the `.env` file and close the editor.

---

## Running the Application

### Method 1: Using Run Scripts (Recommended)

**Windows:**
```cmd
# From BrandCraft root directory
run.bat
```

**macOS/Linux:**
```bash
# Make script executable first
chmod +x run.sh

# Run the script
./run.sh
```

### Method 2: Manual Start

1. **Activate Virtual Environment**

   **Windows:**
   ```cmd
   cd backend
   venv\Scripts\activate
   ```

   **macOS/Linux:**
   ```bash
   cd backend
   source venv/bin/activate
   ```

2. **Start Server**
   ```bash
   python main.py
   ```

   Or using uvicorn:
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

### 3. Access Application

Open your web browser and navigate to:
```
http://localhost:8000
```

You should see the BrandCraft landing page!

---

## First-Time Setup

### 1. Create Admin Account

1. Click "Create a Brand"
2. Register with the email you set as `ADMIN_EMAIL`
3. Create a password
4. You now have admin access!

### 2. Test AI Features

1. After registration, you'll be on the Brand Creation page
2. Try generating brand names:
   - Enter "organic skincare" as your idea
   - Click "Generate Names"
3. Test other AI tools:
   - Logo generator
   - Tagline generator
   - Chat assistant

### 3. Create Your First Brand

1. Fill in the brand registration form
2. Use the AI-generated content if you like
3. Submit the form
4. View your cost estimation
5. Access your dashboard

---

## Troubleshooting

### Issue: "Python not found"

**Solution:**
- Install Python from https://www.python.org/downloads/
- Make sure to check "Add Python to PATH" during installation
- Restart your terminal/command prompt

---

### Issue: "pip not found"

**Solution:**
- Python 3.8+ includes pip by default
- Try using `python -m pip` instead of `pip`
- Or reinstall Python with pip included

---

### Issue: "Module not found" errors

**Solution:**
```bash
# Make sure virtual environment is activated
# Then reinstall dependencies
pip install -r requirements.txt
```

---

### Issue: "API key invalid" or "401 Unauthorized"

**Solution:**
1. Check your `.env` file for correct API keys
2. Ensure no extra spaces before or after the keys
3. Verify keys are valid:
   - Hugging Face: Check at https://huggingface.co/settings/tokens
   - Groq: Check at https://console.groq.com/keys
4. Restart the application after updating `.env`

---

### Issue: "Database locked" error

**Solution:**
1. Stop the application (Ctrl+C)
2. Delete `brandcraft.db` file (this will reset all data)
3. Restart the application
4. Database will be recreated automatically

---

### Issue: "Port 8000 already in use"

**Solution:**

**Option 1: Use different port**
```bash
uvicorn main:app --reload --port 8001
```
Then access at http://localhost:8001

**Option 2: Kill process using port 8000**

**Windows:**
```cmd
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

**macOS/Linux:**
```bash
lsof -ti:8000 | xargs kill -9
```

---

### Issue: Frontend not loading or showing blank page

**Solution:**
1. Check browser console (F12) for errors
2. Verify file structure:
   ```
   frontend/
   ├── index.html
   ├── css/
   │   └── style.css
   └── js/
       └── app.js
   ```
3. Clear browser cache (Ctrl+Shift+Delete)
4. Try different browser

---

### Issue: AI generation taking too long or failing

**Solution:**
1. Check internet connection
2. Verify API keys are correct
3. Wait 30-60 seconds (AI generation can be slow)
4. Check API rate limits:
   - Hugging Face: https://huggingface.co/pricing
   - Groq: https://console.groq.com/
5. If using free tier, you may hit rate limits

---

### Issue: Images not loading after logo generation

**Solution:**
- Logo is generated as base64 data URL
- Should display automatically
- If not showing, check browser console for errors
- Try regenerating the logo

---

### Issue: Can't login after registration

**Solution:**
1. Verify email and password are correct
2. Check if user was created (database issue)
3. Try registering with different email
4. Check backend logs for error messages

---

### Issue: Admin dashboard not accessible

**Solution:**
1. Verify you registered with the email set in `ADMIN_EMAIL`
2. Check `.env` file for correct admin email
3. Role is set during registration, not login
4. If needed, manually update database:
   ```sql
   UPDATE users SET role='ADMIN' WHERE email='your@email.com';
   ```

---

## Advanced Configuration

### Custom Port

Edit `backend/main.py`:
```python
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)  # Change port here
```

### Database Path

Edit `.env`:
```env
DATABASE_URL=sqlite+aiosqlite:///./path/to/your/database.db
```

### CORS Settings

Edit `backend/main.py` to restrict origins:
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8000", "http://yourdomain.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

---

## Production Deployment

For production deployment, consider:

1. **Use PostgreSQL instead of SQLite**
2. **Set up proper CORS**
3. **Use environment-specific `.env` files**
4. **Enable HTTPS**
5. **Use production ASGI server** (Gunicorn + Uvicorn)
6. **Set up monitoring and logging**
7. **Implement rate limiting**
8. **Use reverse proxy** (Nginx)

---

## Stopping the Application

**Method 1: Keyboard**
Press `Ctrl+C` in the terminal where the server is running

**Method 2: Close Terminal**
Simply close the terminal window

**Note:** Virtual environment automatically deactivates when terminal closes

---

## Updating Dependencies

To update all packages:
```bash
pip install --upgrade -r requirements.txt
```

---

## Getting Help

If you encounter issues not covered here:

1. Check the README.md for general information
2. Review API_DOCUMENTATION.md for API details
3. Check backend terminal for error logs
4. Verify all setup steps were completed
5. Ensure API keys are valid and have credits

---

## Next Steps

After successful setup:
1. Create your first brand
2. Explore all AI features
3. Generate marketing content
4. Track your brand analytics
5. If admin, explore the admin dashboard

---

**Congratulations!** 🎉 You've successfully set up BrandCraft!

Start creating amazing brands with AI! 🚀
