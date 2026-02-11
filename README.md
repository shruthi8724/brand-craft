# 🚀 BrandCraft - AI-Powered Branding Platform

**Version:** 2.0.0  
**Region:** India  
**Currency:** INR (₹)

Complete, production-ready AI branding platform with improved error handling, beautiful UI, and robust architecture.

## ✨ Features

- 🎯 **AI Brand Name Generation** - 10 unique suggestions using Groq LLaMA-3.3-70B
- 🎨 **Logo Creation** - Professional logos with Stable Diffusion XL
- ✍️ **Tagline Generator** - 3 creative slogans
- 💬 **AI Branding Assistant** - Strategic guidance with IBM Granite
- 📝 **Text Summarization** - Condense business documents
- 💰 **Cost Estimation** - Accurate launch costs for India (INR)
- 📊 **Analytics Dashboard** - Track revenue, profit/loss, customers
- 👑 **Admin Panel** - Platform management and insights

## 🏗️ Tech Stack

**Backend:**
- FastAPI (Python 3.8+)
- SQLAlchemy ORM + SQLite
- JWT Authentication
- Async/await architecture
- Comprehensive error handling

**Frontend:**
- Pure HTML5, CSS3, JavaScript
- Beautiful distinctive design
- Google Fonts (Playfair Display + DM Sans)
- Responsive & animated
- No frameworks required

**AI Models:**
1. IBM Granite 3.0-8B - Chat, summarization, sentiment
2. Groq LLaMA-3.3-70B - Text generation, names, taglines
3. Stable Diffusion XL - Logo generation

## 📁 Structure

```
BrandCraft/
├── backend/
│   ├── main.py                 # FastAPI app
│   ├── requirements.txt
│   ├── .env.example
│   ├── routes/                 # API endpoints
│   ├── services/ai_service.py  # AI integrations
│   ├── models/database.py      # SQLAlchemy models
│   ├── schemas/schemas.py      # Pydantic validation
│   ├── auth/auth.py            # JWT auth
│   └── utils/database.py       # DB utilities
├── frontend/
│   ├── index.html
│   ├── css/style.css
│   └── js/app.js
└── .env.example
```

## 🚀 Quick Start

### 1. Get API Keys

**Hugging Face:**
1. Go to https://huggingface.co/settings/tokens
2. Create new token (read permission)
3. Copy token

**Groq:**
1. Go to https://console.groq.com/keys
2. Create API key
3. Copy key

### 2. Setup

```bash
cd BrandCraft/backend
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate

pip install -r requirements.txt
```

### 3. Configure

```bash
cp .env.example .env
# Edit .env and add your API keys
```

Required in `.env`:
```env
HF_API_KEY=hf_your_key_here
GROQ_API_KEY=gsk_your_key_here
SECRET_KEY=generate_with_python_secrets
ADMIN_EMAIL=admin@brandcraft.com
```

Generate SECRET_KEY:
```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

### 4. Run

```bash
python main.py
```

Open: **http://localhost:8000**

## 📖 User Guide

### Create Account
1. Click "Create a Brand"
2. Enter name, email, password
3. Redirected to brand creation

### Use AI Tools
1. **Brand Names:** Enter idea → Get 10 suggestions
2. **Logo:** Select style/color → Generate logo
3. **Taglines:** Enter brand + industry → Get 3 options
4. **Chat:** Ask branding questions
5. **Summarize:** Paste long text → Get summary

### Create Brand
1. Fill registration form
2. Submit → Get cost estimation
3. Access dashboard

### Dashboard
**Not Launched:**
- View checklist
- Mark as launched

**Launched:**
- Track revenue/expenses
- Update analytics
- View profit/loss

### Admin Access
Register with email from `ADMIN_EMAIL` to get admin role.

## 🔌 API Endpoints

### Authentication
- `POST /api/auth/register` - Create account
- `POST /api/auth/login` - Login
- `GET /api/auth/me` - Get current user

### AI Services
- `POST /api/ai/brand-names` - Generate names
- `POST /api/ai/taglines` - Generate taglines
- `POST /api/ai/logo` - Generate logo
- `POST /api/ai/chat` - Chat assistant
- `POST /api/ai/summarize` - Summarize text
- `POST /api/ai/cost-estimation` - Estimate costs

### Brands
- `POST /api/brands/` - Create brand
- `GET /api/brands/my-brand` - Get my brand
- `PUT /api/brands/{id}` - Update brand
- `GET /api/brands/{id}/analytics` - Get analytics
- `PUT /api/brands/{id}/analytics` - Update analytics

### Admin
- `GET /api/admin/metrics` - Platform metrics
- `GET /api/admin/brands` - All brands (filterable)

## 🔒 Security Features

✅ Environment variables only  
✅ JWT authentication  
✅ Password hashing (bcrypt)  
✅ Role-based access control  
✅ Input validation (Pydantic)  
✅ SQL injection prevention  
✅ Error handling & logging  

## 🎨 Design Features

- **Distinctive Typography:** Playfair Display + DM Sans
- **Bold Color Palette:** Primary blue, accent pink, success green
- **Smooth Animations:** Fade-ins, hover effects, transitions
- **Responsive Layout:** Mobile-friendly grid system
- **Modern UI:** Rounded corners, shadows, gradients

## 🐛 Troubleshooting

### API Key Errors
- Verify keys in `.env`
- Check no extra spaces
- Ensure keys are valid

### Database Locked
- Stop server (Ctrl+C)
- Delete `brandcraft.db`
- Restart server

### Port In Use
```bash
# Use different port
python main.py --port 8001
```

### AI Generation Fails
- Check internet connection
- Wait and retry (rate limits)
- Verify API credits

## 📊 Database Schema

**Users:**
- id, name, email, hashed_password, role, is_active, created_at

**Brands:**
- id, brand_name, tagline, industry, founder details, vision, mission,
  logo_url, status, launch_date, estimated_cost, owner_id, timestamps

**Analytics:**
- id, brand_id, monthly_revenue, monthly_expenses, profit_loss,
  customer_count, growth_rate, sentiment_score, updated_at

## 🎓 Learning Outcomes

- FastAPI development
- Async Python programming
- JWT authentication
- AI API integration
- Frontend without frameworks
- Database design (SQLAlchemy)
- RESTful API patterns
- Error handling strategies

## 📝 Code Quality

- ✅ No placeholders
- ✅ No TODOs
- ✅ Complete error handling
- ✅ Comprehensive logging
- ✅ Input validation
- ✅ Type hints
- ✅ Clean architecture

## 🌟 Highlights

1. **Production-Ready:** Works out of the box
2. **Error Handling:** Comprehensive try-catch blocks
3. **Beautiful UI:** Distinctive, memorable design
4. **Fast Performance:** Async architecture
5. **Secure:** Best practices implemented
6. **Well-Documented:** Clear code & comments
7. **Scalable:** Modular structure

## 📄 License

Educational/Academic use

## 🎉 Credits

- IBM Granite for branding AI
- Groq for fast LLM inference
- Stable Diffusion XL for images
- Hugging Face for model hosting

---

**BrandCraft** - Empowering Indian entrepreneurs with AI! 🚀🇮🇳
