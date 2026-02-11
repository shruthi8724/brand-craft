# BrandCraft API Documentation

## Base URL
```
http://localhost:8000
```

## Authentication

All protected endpoints require a Bearer token in the Authorization header:
```
Authorization: Bearer {your_jwt_token}
```

Get tokens from `/api/auth/register` or `/api/auth/login` endpoints.

---

## 1. Authentication Endpoints

### 1.1 Register User

**Endpoint:** `POST /api/auth/register`

**Description:** Create a new user account

**Request Body:**
```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "password": "securepassword123"
}
```

**Response:** `200 OK`
```json
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "token_type": "bearer",
  "user": {
    "id": 1,
    "name": "John Doe",
    "email": "john@example.com",
    "role": "USER"
  }
}
```

**Errors:**
- `400`: Email already registered

---

### 1.2 Login User

**Endpoint:** `POST /api/auth/login`

**Description:** Authenticate existing user

**Request Body:**
```json
{
  "email": "john@example.com",
  "password": "securepassword123"
}
```

**Response:** `200 OK`
```json
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "token_type": "bearer",
  "user": {
    "id": 1,
    "name": "John Doe",
    "email": "john@example.com",
    "role": "USER"
  }
}
```

**Errors:**
- `401`: Incorrect email or password

---

## 2. AI Service Endpoints

### 2.1 Generate Brand Names

**Endpoint:** `POST /api/ai/brand-names`

**Authentication:** Required

**Description:** Generate 10 unique brand name suggestions

**Request Body:**
```json
{
  "idea": "organic skincare products",
  "industry": "Healthcare"
}
```

**Response:** `200 OK`
```json
{
  "names": [
    "PureGlow",
    "NaturaSkin",
    "EcoRadiance",
    "GreenBeauty",
    "OrganicAura",
    "BioEssence",
    "PureVita",
    "NaturalCharm",
    "EarthGlow",
    "VerdantCare"
  ]
}
```

---

### 2.2 Generate Taglines

**Endpoint:** `POST /api/ai/taglines`

**Authentication:** Required

**Description:** Generate 3 creative taglines

**Request Body:**
```json
{
  "brand_name": "PureGlow",
  "industry": "Healthcare",
  "values": "Natural, Sustainable"
}
```

**Response:** `200 OK`
```json
{
  "taglines": [
    "Nature's Beauty, Naturally Yours",
    "Glow with Pure Confidence",
    "Where Nature Meets Radiance"
  ]
}
```

---

### 2.3 Generate Logo

**Endpoint:** `POST /api/ai/logo`

**Authentication:** Required

**Description:** Generate a professional logo using Stable Diffusion XL

**Request Body:**
```json
{
  "brand_name": "PureGlow",
  "style": "minimalist",
  "color": "green"
}
```

**Style Options:**
- `minimalist`
- `modern`
- `vintage`
- `abstract`
- `geometric`

**Color Options:**
- `blue`
- `red`
- `green`
- `orange`
- `purple`
- `multicolor`

**Response:** `200 OK`
```json
{
  "logo_url": "data:image/png;base64,iVBORw0KG...",
  "prompt_used": "Professional logo design for 'PureGlow', minimalist style..."
}
```

---

### 2.4 AI Branding Chat

**Endpoint:** `POST /api/ai/chat`

**Authentication:** Required

**Description:** Get branding guidance from AI assistant

**Request Body:**
```json
{
  "message": "How do I define my brand's target audience?",
  "brand_context": null
}
```

**Response:** `200 OK`
```json
{
  "response": "To define your target audience effectively, start by analyzing demographics..."
}
```

---

### 2.5 Summarize Text

**Endpoint:** `POST /api/ai/summarize`

**Authentication:** Required

**Description:** Summarize long business text

**Request Body:**
```json
{
  "text": "Your long business description or plan here... (up to 10,000 characters)"
}
```

**Response:** `200 OK`
```json
{
  "summary": "Concise 3-4 sentence summary of the text..."
}
```

---

### 2.6 Generate Product Description

**Endpoint:** `POST /api/ai/product-description`

**Authentication:** Required

**Description:** Create compelling product descriptions

**Request Body:**
```json
{
  "product_name": "Natural Face Cream",
  "features": "Organic ingredients, Anti-aging, SPF 30, Hydrating",
  "target_audience": "Women aged 25-45"
}
```

**Response:** `200 OK`
```json
{
  "description": "Discover the transformative power of nature with our Natural Face Cream..."
}
```

---

### 2.7 Generate Social Media Content

**Endpoint:** `POST /api/ai/social-media`

**Authentication:** Required

**Description:** Create platform-specific social media posts

**Request Body:**
```json
{
  "brand_name": "PureGlow",
  "topic": "New product launch",
  "platform": "instagram"
}
```

**Platform Options:**
- `instagram` - Visual, emoji-rich, 2-3 sentences
- `twitter` - Concise, under 280 characters, hashtags
- `linkedin` - Professional, thought-leadership
- `facebook` - Conversational, community-focused

**Response:** `200 OK`
```json
{
  "content": "✨ Introducing our latest innovation! 🌿 The Natural Face Cream you've been waiting for..."
}
```

---

### 2.8 Generate Email Marketing

**Endpoint:** `POST /api/ai/email-marketing`

**Authentication:** Required

**Description:** Create marketing email campaigns

**Request Body:**
```json
{
  "brand_name": "PureGlow",
  "purpose": "Product launch announcement",
  "target_audience": "Existing customers"
}
```

**Response:** `200 OK`
```json
{
  "subject": "Introducing Our Latest Innovation - Natural Face Cream",
  "body": "Dear Valued Customer,\n\nWe're excited to announce..."
}
```

---

### 2.9 Generate Brand Story

**Endpoint:** `POST /api/ai/brand-story`

**Authentication:** Required

**Description:** Create one-page brand narrative

**Request Body:**
```json
{
  "brand_name": "PureGlow",
  "industry": "Healthcare",
  "vision": "Sustainable beauty for all",
  "mission": "Provide natural skincare solutions"
}
```

**Response:** `200 OK`
```json
{
  "story": "In a world where beauty products are filled with chemicals, PureGlow was born..."
}
```

---

### 2.10 Analyze Sentiment

**Endpoint:** `POST /api/ai/sentiment`

**Authentication:** Required

**Description:** Analyze sentiment of customer feedback or text

**Request Body:**
```json
{
  "text": "I absolutely love this product! It's amazing and works perfectly."
}
```

**Response:** `200 OK`
```json
{
  "sentiment": "Positive",
  "score": 0.92
}
```

**Sentiment Values:**
- `Positive` - Favorable feedback
- `Neutral` - Mixed or neutral feedback
- `Negative` - Unfavorable feedback

**Score:** Float between 0.0 and 1.0 indicating confidence

---

### 2.11 Estimate Launch Cost

**Endpoint:** `POST /api/ai/cost-estimation`

**Authentication:** Required

**Description:** Estimate brand launch costs for India (INR)

**Request Body:**
```json
{
  "brand_name": "PureGlow",
  "industry": "Healthcare",
  "launch_timeline": "3-6 months"
}
```

**Timeline Options:**
- `1-3 months`
- `3-6 months`
- `6-12 months`
- `12+ months`

**Response:** `200 OK`
```json
{
  "total_cost": 250000,
  "breakdown": {
    "branding": 50000,
    "marketing": 100000,
    "website": 75000,
    "legal": 25000
  }
}
```

---

## 3. Brand Endpoints

### 3.1 Create Brand

**Endpoint:** `POST /api/brands/`

**Authentication:** Required

**Description:** Create a new brand (one per user)

**Request Body:**
```json
{
  "brand_name": "PureGlow",
  "tagline": "Nature's Beauty, Naturally Yours",
  "industry": "Healthcare",
  "founder_name": "Jane Smith",
  "founder_email": "jane@pureglow.com",
  "founder_phone": "+91-9876543210",
  "vision": "Sustainable beauty accessible to all",
  "mission": "Provide effective natural skincare solutions",
  "value_proposition": "100% organic, cruelty-free products",
  "target_audience": "Women aged 25-45 seeking natural beauty",
  "logo_url": "data:image/png;base64,...",
  "logo_style": "minimalist",
  "logo_color": "green",
  "brand_story": "Our brand story...",
  "launch_timeline": "3-6 months"
}
```

**Required Fields:**
- `brand_name`
- `industry`
- `founder_name`
- `founder_email`
- `founder_phone`
- `launch_timeline`

**Response:** `200 OK`
```json
{
  "id": 1,
  "brand_name": "PureGlow",
  "tagline": "Nature's Beauty, Naturally Yours",
  "industry": "Healthcare",
  "status": "NOT_LAUNCHED",
  "created_at": "2024-02-10T10:30:00",
  "launch_date": null,
  "estimated_cost": 0.0,
  "owner_id": 1
}
```

**Errors:**
- `400`: User already has a brand

---

### 3.2 Get My Brand

**Endpoint:** `GET /api/brands/my-brand`

**Authentication:** Required

**Description:** Get current user's brand details

**Response:** `200 OK`
```json
{
  "id": 1,
  "brand_name": "PureGlow",
  "tagline": "Nature's Beauty, Naturally Yours",
  "industry": "Healthcare",
  "founder_name": "Jane Smith",
  "founder_email": "jane@pureglow.com",
  "founder_phone": "+91-9876543210",
  "vision": "Sustainable beauty accessible to all",
  "mission": "Provide effective natural skincare solutions",
  "value_proposition": "100% organic, cruelty-free products",
  "target_audience": "Women aged 25-45 seeking natural beauty",
  "logo_url": "data:image/png;base64,...",
  "logo_style": "minimalist",
  "logo_color": "green",
  "brand_story": "Our brand story...",
  "status": "NOT_LAUNCHED",
  "launch_date": null,
  "launch_timeline": "3-6 months",
  "estimated_cost": 250000.0,
  "cost_breakdown": "{\"branding\":50000,...}",
  "owner_id": 1,
  "created_at": "2024-02-10T10:30:00",
  "updated_at": "2024-02-10T10:30:00"
}
```

**Errors:**
- `404`: User doesn't have a brand yet

---

### 3.3 Update Brand

**Endpoint:** `PUT /api/brands/{brand_id}`

**Authentication:** Required

**Description:** Update brand details

**Request Body (all fields optional):**
```json
{
  "brand_name": "PureGlow Pro",
  "tagline": "New tagline",
  "status": "LAUNCHED",
  "launch_date": "2024-02-10T00:00:00",
  "estimated_cost": 300000,
  "cost_breakdown": "{\"branding\":60000,...}"
}
```

**Response:** `200 OK`
```json
{
  "id": 1,
  "brand_name": "PureGlow Pro",
  "status": "LAUNCHED",
  ...
}
```

**Errors:**
- `404`: Brand not found

---

### 3.4 Get Brand Analytics

**Endpoint:** `GET /api/brands/{brand_id}/analytics`

**Authentication:** Required

**Description:** Get brand performance analytics

**Response:** `200 OK`
```json
{
  "monthly_revenue": 500000.0,
  "monthly_expenses": 300000.0,
  "profit_loss": 200000.0,
  "customer_count": 150,
  "growth_rate": 0.0,
  "sentiment_score": 0.0
}
```

---

### 3.5 Update Analytics

**Endpoint:** `PUT /api/brands/{brand_id}/analytics`

**Authentication:** Required

**Description:** Update brand analytics data

**Request Body (all fields optional):**
```json
{
  "monthly_revenue": 600000.0,
  "monthly_expenses": 350000.0,
  "customer_count": 200
}
```

**Response:** `200 OK`
```json
{
  "monthly_revenue": 600000.0,
  "monthly_expenses": 350000.0,
  "profit_loss": 250000.0,
  "customer_count": 200,
  "growth_rate": 0.0,
  "sentiment_score": 0.0
}
```

---

## 4. Admin Endpoints

**Note:** All admin endpoints require admin role.

### 4.1 Get Platform Metrics

**Endpoint:** `GET /api/admin/metrics`

**Authentication:** Required (Admin only)

**Description:** Get overall platform statistics

**Response:** `200 OK`
```json
{
  "total_users": 25,
  "total_brands": 20,
  "launched_brands": 8,
  "not_launched_brands": 12
}
```

**Errors:**
- `403`: Admin access required

---

### 4.2 Get All Brands

**Endpoint:** `GET /api/admin/brands`

**Authentication:** Required (Admin only)

**Description:** Get all brands with optional filtering

**Query Parameters:**
- `status` (optional): Filter by status (`LAUNCHED`, `NOT_LAUNCHED`)
- `search` (optional): Search brand names

**Examples:**
```
GET /api/admin/brands
GET /api/admin/brands?status=LAUNCHED
GET /api/admin/brands?search=Pure
GET /api/admin/brands?status=LAUNCHED&search=Pure
```

**Response:** `200 OK`
```json
[
  {
    "id": 1,
    "brand_name": "PureGlow",
    "founder_name": "Jane Smith",
    "industry": "Healthcare",
    "status": "LAUNCHED",
    "created_at": "2024-02-10T10:30:00"
  },
  ...
]
```

---

### 4.3 Get Brand Statistics

**Endpoint:** `GET /api/admin/brands/stats`

**Authentication:** Required (Admin only)

**Description:** Get brand creation statistics

**Response:** `200 OK`
```json
{
  "by_status": {
    "LAUNCHED": 8,
    "NOT_LAUNCHED": 12
  },
  "monthly_creation": [
    {
      "month": "2024-01",
      "count": 5
    },
    {
      "month": "2024-02",
      "count": 15
    }
  ]
}
```

---

## Error Responses

All endpoints may return the following error responses:

### 400 Bad Request
```json
{
  "detail": "Error message describing the issue"
}
```

### 401 Unauthorized
```json
{
  "detail": "Could not validate credentials"
}
```

### 403 Forbidden
```json
{
  "detail": "Admin access required"
}
```

### 404 Not Found
```json
{
  "detail": "Resource not found"
}
```

### 500 Internal Server Error
```json
{
  "detail": "Error: Detailed error message"
}
```

---

## Rate Limiting

Currently, there are no rate limits on the API. In production, consider implementing:
- Rate limiting per user/IP
- API key throttling
- Request queuing for AI endpoints

---

## Best Practices

1. **Store tokens securely** - Use localStorage or sessionStorage
2. **Handle token expiration** - Implement refresh logic
3. **Validate inputs** - Client-side validation before API calls
4. **Handle errors gracefully** - Show user-friendly error messages
5. **Loading states** - Display loading indicators for AI operations
6. **Optimize requests** - Cache responses when appropriate

---

## Postman Collection

To test the API with Postman:

1. Create a new collection "BrandCraft API"
2. Set base URL variable: `{{base_url}}` = `http://localhost:8000`
3. Import endpoints from this documentation
4. For authenticated requests:
   - Add Authorization header
   - Type: Bearer Token
   - Token: (from login/register response)

---

## WebSocket Support

Currently not implemented. Future versions may include:
- Real-time chat with AI assistant
- Live analytics updates
- Notification system

---

For more information, see the main README.md file.
