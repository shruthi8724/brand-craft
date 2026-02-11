from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
import json
import logging

from schemas.schemas import (
    BrandCreate, BrandUpdate, BrandResponse, BrandDetailResponse,
    AnalyticsUpdate, AnalyticsResponse
)
from models.database import User, Brand, BrandAnalytics
from auth.auth import get_current_user
from utils.database import get_db

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/brands", tags=["Brands"])

@router.post("/", response_model=BrandResponse, status_code=status.HTTP_201_CREATED)
async def create_brand(
    brand_data: BrandCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Create a new brand (one per user)."""
    try:
        result = await db.execute(select(Brand).where(Brand.owner_id == current_user.id))
        existing_brand = result.scalar_one_or_none()
        
        if existing_brand:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="You already have a brand. Each user can create only one brand."
            )
        
        new_brand = Brand(
            brand_name=brand_data.brand_name.strip(),
            tagline=brand_data.tagline.strip() if brand_data.tagline else None,
            industry=brand_data.industry.strip(),
            founder_name=brand_data.founder_name.strip(),
            founder_email=brand_data.founder_email.lower(),
            founder_phone=brand_data.founder_phone.strip(),
            vision=brand_data.vision,
            mission=brand_data.mission,
            value_proposition=brand_data.value_proposition,
            target_audience=brand_data.target_audience,
            logo_url=brand_data.logo_url,
            logo_style=brand_data.logo_style,
            logo_color=brand_data.logo_color,
            brand_story=brand_data.brand_story,
            launch_timeline=brand_data.launch_timeline,
            owner_id=current_user.id,
            status="NOT_LAUNCHED"
        )
        
        db.add(new_brand)
        await db.commit()
        await db.refresh(new_brand)
        
        analytics = BrandAnalytics(brand_id=new_brand.id)
        db.add(analytics)
        await db.commit()
        
        logger.info(f"Brand created: {new_brand.brand_name} by {current_user.email}")
        return new_brand
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Brand creation error: {e}")
        await db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to create brand. Please try again."
        )

@router.get("/my-brand", response_model=BrandDetailResponse)
async def get_my_brand(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get current user's brand details."""
    result = await db.execute(select(Brand).where(Brand.owner_id == current_user.id))
    brand = result.scalar_one_or_none()
    
    if not brand:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="You don't have a brand yet. Please create one first."
        )
    
    return brand

@router.put("/{brand_id}", response_model=BrandResponse)
async def update_brand(
    brand_id: int,
    brand_data: BrandUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Update brand details."""
    try:
        result = await db.execute(
            select(Brand).where(Brand.id == brand_id, Brand.owner_id == current_user.id)
        )
        brand = result.scalar_one_or_none()
        
        if not brand:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Brand not found or you don't have permission to edit it."
            )
        
        for field, value in brand_data.dict(exclude_unset=True).items():
            setattr(brand, field, value)
        
        await db.commit()
        await db.refresh(brand)
        
        logger.info(f"Brand updated: {brand.brand_name}")
        return brand
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Brand update error: {e}")
        await db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to update brand. Please try again."
        )

@router.get("/{brand_id}/analytics", response_model=AnalyticsResponse)
async def get_brand_analytics(
    brand_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get brand analytics and performance metrics."""
    result = await db.execute(
        select(Brand).where(Brand.id == brand_id, Brand.owner_id == current_user.id)
    )
    brand = result.scalar_one_or_none()
    
    if not brand:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Brand not found."
        )
    
    result = await db.execute(
        select(BrandAnalytics).where(BrandAnalytics.brand_id == brand_id)
    )
    analytics = result.scalar_one_or_none()
    
    if not analytics:
        analytics = BrandAnalytics(brand_id=brand_id)
        db.add(analytics)
        await db.commit()
        await db.refresh(analytics)
    
    return analytics

@router.put("/{brand_id}/analytics", response_model=AnalyticsResponse)
async def update_brand_analytics(
    brand_id: int,
    analytics_data: AnalyticsUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Update brand analytics data."""
    try:
        result = await db.execute(
            select(Brand).where(Brand.id == brand_id, Brand.owner_id == current_user.id)
        )
        brand = result.scalar_one_or_none()
        
        if not brand:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Brand not found."
            )
        
        result = await db.execute(
            select(BrandAnalytics).where(BrandAnalytics.brand_id == brand_id)
        )
        analytics = result.scalar_one_or_none()
        
        if not analytics:
            analytics = BrandAnalytics(brand_id=brand_id)
            db.add(analytics)
        
        for field, value in analytics_data.dict(exclude_unset=True).items():
            setattr(analytics, field, value)
        
        analytics.profit_loss = analytics.monthly_revenue - analytics.monthly_expenses
        
        await db.commit()
        await db.refresh(analytics)
        
        logger.info(f"Analytics updated for brand: {brand.brand_name}")
        return analytics
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Analytics update error: {e}")
        await db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to update analytics. Please try again."
        )
