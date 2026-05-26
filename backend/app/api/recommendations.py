from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_user
from app.db.database import get_db
from app.models.user import User
from app.schemas.recommendation import (
    PopularPinListResponse,
    RecommendationListResponse,
)
from app.services.recommendation_service import RecommendationService


router = APIRouter(
    prefix="/recommendations",
    tags=["Recommendations"],
)


@router.get(
    "/me",
    response_model=RecommendationListResponse,
)
def get_my_recommendations(
    limit: int = Query(default=20, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    recommendations = RecommendationService.get_recommendations_for_user(
        db=db,
        current_user=current_user,
        limit=limit,
    )

    return {
        "status": "success",
        "message": "Recommendations retrieved successfully",
        "data": recommendations,
    }


@router.get(
    "/popular",
    response_model=PopularPinListResponse,
)
def get_popular_pins(
    limit: int = Query(default=20, ge=1, le=100),
    db: Session = Depends(get_db),
):
    popular_pins = RecommendationService.get_popular_pins(
        db=db,
        limit=limit,
    )

    return {
        "status": "success",
        "message": "Popular pins retrieved successfully",
        "data": popular_pins,
    }