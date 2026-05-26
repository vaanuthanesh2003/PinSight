from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_user
from app.db.database import get_db
from app.models.user import User
from app.schemas.event import AnalyticsSummaryResponse
from app.services.event_service import EventService


router = APIRouter(
    prefix="/analytics",
    tags=["Analytics"],
)


@router.get(
    "/me/summary",
    response_model=AnalyticsSummaryResponse,
)
def get_my_analytics_summary(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    summary = EventService.get_user_analytics_summary(
        db=db,
        current_user=current_user,
    )

    return {
        "status": "success",
        "message": "Analytics summary retrieved successfully",
        "data": summary,
    }