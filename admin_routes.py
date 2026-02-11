from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from typing import List
import logging

from schemas.schemas import AdminMetrics, BrandListItem
from models.database import User, Brand
from auth.auth import get_current_admin
from utils.database import get_db

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/admin", tags=["Admin"])

@router.get("/metrics", response_model=AdminMetrics)
async def get_admin_metrics(
    current_admin: User = Depends(get_current_admin),
    db: AsyncSession = Depends(get_db)
):
    """Get admin dashboard metrics."""
    try:
        result = await db.execute(select(func.count(User.id)))
        total_users = result.scalar()
        
        result = await db.execute(select(func.count(Brand.id)))
        total_brands = result.scalar()
        
        result = await db.execute(
            select(func.count(Brand.id)).where(Brand.status == "LAUNCHED")
        )
        launched_brands = result.scalar()
        
        result = await db.execute(
            select(func.count(Brand.id)).where(Brand.status == "NOT_LAUNCHED")
        )
        not_launched_brands = result.scalar()
        
        return {
            "total_users": total_users,
            "total_brands": total_brands,
            "launched_brands": launched_brands,
            "not_launched_brands": not_launched_brands
        }
    except Exception as e:
        logger.error(f"Admin metrics error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to fetch metrics."
        )

@router.get("/brands", response_model=List[BrandListItem])
async def get_all_brands(
    status: str = None,
    search: str = None,
    current_admin: User = Depends(get_current_admin),
    db: AsyncSession = Depends(get_db)
):
    """Get all brands with optional filtering."""
    try:
        query = select(Brand)
        
        if status:
            query = query.where(Brand.status == status)
        
        if search:
            query = query.where(Brand.brand_name.ilike(f"%{search}%"))
        
        query = query.order_by(Brand.created_at.desc())
        
        result = await db.execute(query)
        brands = result.scalars().all()
        
        return brands
    except Exception as e:
        logger.error(f"Admin brands fetch error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to fetch brands."
        )
