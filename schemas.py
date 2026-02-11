from pydantic import BaseModel, EmailStr, Field, validator
from typing import Optional, List
from datetime import datetime

# ============================================
# User Schemas
# ============================================

class UserCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    email: EmailStr
    password: str = Field(..., min_length=6, max_length=100)

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    role: str
    is_active: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str
    user: UserResponse

# ============================================
# Brand Schemas
# ============================================

class BrandCreate(BaseModel):
    brand_name: str = Field(..., min_length=2, max_length=100)
    tagline: Optional[str] = Field(None, max_length=200)
    industry: str = Field(..., min_length=2, max_length=100)
    founder_name: str = Field(..., min_length=2, max_length=100)
    founder_email: EmailStr
    founder_phone: str = Field(..., min_length=10, max_length=20)
    vision: Optional[str] = Field(None, max_length=1000)
    mission: Optional[str] = Field(None, max_length=1000)
    value_proposition: Optional[str] = Field(None, max_length=1000)
    target_audience: Optional[str] = Field(None, max_length=500)
    logo_url: Optional[str] = None
    logo_style: Optional[str] = None
    logo_color: Optional[str] = None
    brand_story: Optional[str] = None
    launch_timeline: str

class BrandUpdate(BaseModel):
    brand_name: Optional[str] = Field(None, min_length=2, max_length=100)
    tagline: Optional[str] = Field(None, max_length=200)
    status: Optional[str] = None
    launch_date: Optional[datetime] = None
    estimated_cost: Optional[float] = None
    cost_breakdown: Optional[str] = None

class BrandResponse(BaseModel):
    id: int
    brand_name: str
    tagline: Optional[str]
    industry: str
    status: str
    created_at: datetime
    launch_date: Optional[datetime]
    estimated_cost: float
    owner_id: int
    
    class Config:
        from_attributes = True

class BrandDetailResponse(BrandResponse):
    founder_name: str
    founder_email: str
    founder_phone: str
    vision: Optional[str]
    mission: Optional[str]
    value_proposition: Optional[str]
    target_audience: Optional[str]
    logo_url: Optional[str]
    logo_style: Optional[str]
    logo_color: Optional[str]
    brand_story: Optional[str]
    launch_timeline: str
    cost_breakdown: Optional[str]

# ============================================
# AI Request/Response Schemas
# ============================================

class BrandNameRequest(BaseModel):
    idea: str = Field(..., min_length=3, max_length=500)
    industry: Optional[str] = Field(None, max_length=100)

class BrandNameResponse(BaseModel):
    names: List[str]

class TaglineRequest(BaseModel):
    brand_name: str = Field(..., min_length=2, max_length=100)
    industry: str = Field(..., min_length=2, max_length=100)
    values: Optional[str] = Field(None, max_length=200)

class TaglineResponse(BaseModel):
    taglines: List[str]

class LogoRequest(BaseModel):
    brand_name: str = Field(..., min_length=2, max_length=100)
    style: str = Field(..., description="minimalist, modern, vintage, abstract, geometric")
    color: str = Field(..., description="blue, red, green, orange, purple, multicolor")

class LogoResponse(BaseModel):
    logo_url: str
    prompt_used: str

class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=1000)
    brand_context: Optional[str] = Field(None, max_length=500)

class ChatResponse(BaseModel):
    response: str

class SummarizationRequest(BaseModel):
    text: str = Field(..., min_length=50, max_length=10000)

class SummarizationResponse(BaseModel):
    summary: str

class ProductDescriptionRequest(BaseModel):
    product_name: str = Field(..., min_length=2, max_length=100)
    features: str = Field(..., min_length=10, max_length=500)
    target_audience: str = Field(..., min_length=5, max_length=200)

class ProductDescriptionResponse(BaseModel):
    description: str

class SocialMediaRequest(BaseModel):
    brand_name: str = Field(..., min_length=2, max_length=100)
    topic: str = Field(..., min_length=5, max_length=200)
    platform: str = Field(..., description="instagram, twitter, linkedin, facebook")

class SocialMediaResponse(BaseModel):
    content: str

class EmailMarketingRequest(BaseModel):
    brand_name: str = Field(..., min_length=2, max_length=100)
    purpose: str = Field(..., min_length=10, max_length=200)
    target_audience: str = Field(..., min_length=5, max_length=200)

class EmailMarketingResponse(BaseModel):
    subject: str
    body: str

class BrandStoryRequest(BaseModel):
    brand_name: str = Field(..., min_length=2, max_length=100)
    industry: str = Field(..., min_length=2, max_length=100)
    vision: str = Field(..., min_length=10, max_length=500)
    mission: str = Field(..., min_length=10, max_length=500)

class BrandStoryResponse(BaseModel):
    story: str

class SentimentRequest(BaseModel):
    text: str = Field(..., min_length=5, max_length=2000)

class SentimentResponse(BaseModel):
    sentiment: str
    score: float

class CostEstimationRequest(BaseModel):
    brand_name: str = Field(..., min_length=2, max_length=100)
    industry: str = Field(..., min_length=2, max_length=100)
    launch_timeline: str

class CostEstimationResponse(BaseModel):
    total_cost: float
    breakdown: dict

# ============================================
# Analytics Schemas
# ============================================

class AnalyticsUpdate(BaseModel):
    monthly_revenue: Optional[float] = Field(None, ge=0)
    monthly_expenses: Optional[float] = Field(None, ge=0)
    customer_count: Optional[int] = Field(None, ge=0)

class AnalyticsResponse(BaseModel):
    monthly_revenue: float
    monthly_expenses: float
    profit_loss: float
    customer_count: int
    growth_rate: float
    sentiment_score: float
    updated_at: datetime
    
    class Config:
        from_attributes = True

# ============================================
# Admin Schemas
# ============================================

class AdminMetrics(BaseModel):
    total_users: int
    total_brands: int
    launched_brands: int
    not_launched_brands: int

class BrandListItem(BaseModel):
    id: int
    brand_name: str
    founder_name: str
    industry: str
    status: str
    created_at: datetime
    
    class Config:
        from_attributes = True

# ============================================
# Error Response Schema
# ============================================

class ErrorResponse(BaseModel):
    detail: str
    error_code: Optional[str] = None
