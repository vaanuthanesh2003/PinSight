from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_user
from app.db.database import get_db
from app.models.user import User
from app.schemas.event import (
    EventCreateRequest,
    EventListResponse,
    EventSingleResponse,
)
from app.services.event_service import EventService


router = APIRouter(
    prefix="/events",
    tags=["Events"],
)


@router.post(
    "",
    response_model=EventSingleResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_event(
    request: EventCreateRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    event = EventService.create_event(
        db=db,
        current_user=current_user,
        event_type=request.event_type,
        pin_id=request.pin_id,
        board_id=request.board_id,
        metadata=request.metadata,
    )

    return {
        "status": "success",
        "message": "Event recorded successfully",
        "data": event,
    }


@router.get(
    "/my",
    response_model=EventListResponse,
)
def get_my_events(
    limit: int = Query(default=100, ge=1, le=500),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    events = EventService.get_my_events(
        db=db,
        current_user=current_user,
        limit=limit,
        offset=offset,
    )

    return {
        "status": "success",
        "message": "Events retrieved successfully",
        "data": events,
    }