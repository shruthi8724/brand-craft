from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
import logging

from schemas.schemas import (
    BrandNameRequest, BrandNameResponse,
    TaglineRequest, TaglineResponse,
    LogoRequest, LogoResponse,
    ChatRequest, ChatResponse,
    SummarizationRequest, SummarizationResponse,
    CostEstimationRequest, CostEstimationResponse
)
from services.ai_service import AIService, AIServiceError
from auth.auth import get_current_user
from models.database import User
from utils.database import get_db

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/ai", tags=["AI Services"])

@router.post("/brand-names", response_model=BrandNameResponse)
async def generate_brand_names(
    request: BrandNameRequest,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Generate 10 unique brand name suggestions using AI."""
    try:
        logger.info(f"User {current_user.email} requesting brand names")
        names = await AIService.generate_brand_names(request.idea, request.industry)
        return {"names": names}
    except AIServiceError as e:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"Brand names generation error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to generate brand names. Please try again."
        )

@router.post("/taglines", response_model=TaglineResponse)
async def generate_taglines(
    request: TaglineRequest,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Generate 3 creative tagline suggestions using AI."""
    try:
        logger.info(f"User {current_user.email} requesting taglines")
        taglines = await AIService.generate_taglines(
            request.brand_name,
            request.industry,
            request.values
        )
        return {"taglines": taglines}
    except AIServiceError as e:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"Tagline generation error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to generate taglines. Please try again."
        )

@router.post("/logo", response_model=LogoResponse)
async def generate_logo(
    request: LogoRequest,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Generate a professional logo using Stable Diffusion XL."""
    try:
        logger.info(f"User {current_user.email} requesting logo generation")
        result = await AIService.generate_logo(
            request.brand_name,
            request.style,
            request.color
        )
        return result
    except AIServiceError as e:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"Logo generation error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to generate logo. Please try again."
        )

@router.post("/chat", response_model=ChatResponse)
async def branding_chat(
    request: ChatRequest,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """AI branding assistant chat for guidance and advice."""
    try:
        response = await AIService.branding_chat(request.message, request.brand_context)
        return {"response": response}
    except AIServiceError as e:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"Chat error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to process chat message. Please try again."
        )

@router.post("/summarize", response_model=SummarizationResponse)
async def summarize_text(
    request: SummarizationRequest,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Summarize long business text into a concise summary."""
    try:
        summary = await AIService.summarize_text(request.text)
        return {"summary": summary}
    except AIServiceError as e:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"Summarization error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to summarize text. Please try again."
        )

@router.post("/cost-estimation", response_model=CostEstimationResponse)
async def estimate_launch_cost(
    request: CostEstimationRequest,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Estimate brand launch costs in INR with detailed breakdown."""
    try:
        logger.info(f"User {current_user.email} requesting cost estimation")
        result = await AIService.estimate_launch_cost(
            request.brand_name,
            request.industry,
            request.launch_timeline
        )
        return result
    except AIServiceError as e:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"Cost estimation error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to estimate costs. Please try again."
        )
