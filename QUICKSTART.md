# BrandCraft - Quick Start Guide

Get BrandCraft running in 5 minutes!

## Prerequisites
✅ Python 3.8+  
✅ Hugging Face API Key  
✅ Groq API Key

## Setup (5 Steps)

### 1️⃣ Install Dependencies
```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate

pip install -r requirements.txt
```

### 2️⃣ Configure Environment
```bash
# Copy template
cp .env.example .env

# Edit .env and add your API keys:
# HF_API_KEY=your_huggingface_key
# GROQ_API_KEY=your_groq_key
# SECRET_KEY=generate_random_key
```

### 3️⃣ Generate Secret Key
```bash
python -c "import secrets; print(secrets.token_hex(32))"
```
Copy output to `.env` as `SECRET_KEY`

### 4️⃣ Run Application
```bash
python main.py
```

### 5️⃣ Open Browser
Navigate to: **http://localhost:8000**

## Get API Keys

### Hugging Face
1. Go to https://huggingface.co/
2. Sign up / Login
3. Settings → Access Tokens
4. Create new token (read permission)

### Groq
1. Go to https://console.groq.com/
2. Sign up / Login
3. API Keys → Create API Key
4. Copy the key

## First Use

1. **Register**: Click "Create a Brand"
2. **Generate**: Use AI tools to create brand name, logo, taglines
3. **Complete**: Fill brand registration form
4. **View**: See cost estimation
5. **Dashboard**: Track your brand

## Admin Access

Register with the email specified in `.env` as `ADMIN_EMAIL` to get admin privileges.

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Python not found | Install from python.org |
| API errors | Check API keys in .env |
| Port in use | Use different port: `--port 8001` |
| Database locked | Delete brandcraft.db and restart |

## File Structure
```
BrandCraft/
├── backend/          # FastAPI application
│   ├── main.py      # Entry point
│   ├── routes/      # API endpoints
│   ├── services/    # AI integrations
│   └── models/      # Database models
└── frontend/         # HTML/CSS/JS
    ├── index.html   # Main page
    ├── css/         # Styles
    └── js/          # Logic
```

## Features

✨ **AI Brand Names** - 10 unique suggestions  
🎨 **Logo Generator** - Professional logos with SDXL  
✍️ **Taglines** - 3 creative slogans  
💬 **AI Chat** - Branding guidance  
📝 **Summarization** - Condense long text  
💰 **Cost Estimation** - Launch budget breakdown  
📊 **Analytics** - Track revenue & profit  
👑 **Admin Dashboard** - Platform insights  

## API Endpoints

- `POST /api/auth/register` - Create account
- `POST /api/auth/login` - Login
- `POST /api/ai/brand-names` - Generate names
- `POST /api/ai/logo` - Generate logo
- `POST /api/ai/taglines` - Generate taglines
- `POST /api/ai/chat` - AI assistant
- `POST /api/brands/` - Create brand
- `GET /api/brands/my-brand` - Get brand
- `GET /api/admin/metrics` - Admin stats

See `API_DOCUMENTATION.md` for complete API reference.

## Tech Stack

**Backend:** FastAPI + SQLAlchemy + JWT  
**Frontend:** HTML + CSS + JavaScript  
**AI Models:**
- IBM Granite 3.0-8B (Hugging Face)
- LLaMA-3.3-70B (Groq)
- Stable Diffusion XL (Hugging Face)

## Support

📚 Detailed Setup: See `SETUP_GUIDE.md`  
📖 Full Documentation: See `README.md`  
🔌 API Reference: See `API_DOCUMENTATION.md`  

## Quick Commands

```bash
# Start server
python main.py

# With auto-reload
uvicorn main:app --reload

# Different port
uvicorn main:app --reload --port 8001

# Check Python version
python --version

# Generate secret key
python -c "import secrets; print(secrets.token_hex(32))"
```

---

**Ready to build amazing brands with AI!** 🚀

For detailed instructions, see `SETUP_GUIDE.md`
