import json
from typing import Any

from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.event import Event
from app.models.user import User


class EventTypes:
    BOARD_CREATED = "BOARD_CREATED"
    PIN_CREATED = "PIN_CREATED"
    PIN_SAVED = "PIN_SAVED"
    PIN_VIEWED = "PIN_VIEWED"
    SEARCH_PERFORMED = "SEARCH_PERFORMED"


class EventService:
    @staticmethod
    def create_event(
        db: Session,
        current_user: User | None,
        event_type: str,
        pin_id: int | None = None,
        board_id: int | None = None,
        metadata: dict[str, Any] | None = None,
        commit: bool = True,
    ) -> Event:
        event = Event(
            user_id=current_user.id if current_user else None,
            event_type=event_type.upper(),
            pin_id=pin_id,
            board_id=board_id,
            metadata_json=json.dumps(metadata) if metadata else None,
        )

        db.add(event)

        if commit:
            db.commit()
            db.refresh(event)

        return event

    @staticmethod
    def get_my_events(
        db: Session,
        current_user: User,
        limit: int = 100,
        offset: int = 0,
    ) -> list[Event]:
        return (
            db.query(Event)
            .filter(Event.user_id == current_user.id)
            .order_by(Event.occurred_at.desc())
            .offset(offset)
            .limit(limit)
            .all()
        )

    @staticmethod
    def count_user_events_by_type(
        db: Session,
        current_user: User,
        event_type: str,
    ) -> int:
        return (
            db.query(func.count(Event.id))
            .filter(
                Event.user_id == current_user.id,
                Event.event_type == event_type,
            )
            .scalar()
            or 0
        )

    @staticmethod
    def get_user_analytics_summary(
        db: Session,
        current_user: User,
    ) -> dict:
        total_events = (
            db.query(func.count(Event.id))
            .filter(Event.user_id == current_user.id)
            .scalar()
            or 0
        )

        return {
            "total_events": total_events,
            "boards_created": EventService.count_user_events_by_type(
                db=db,
                current_user=current_user,
                event_type=EventTypes.BOARD_CREATED,
            ),
            "pins_created": EventService.count_user_events_by_type(
                db=db,
                current_user=current_user,
                event_type=EventTypes.PIN_CREATED,
            ),
            "pins_saved": EventService.count_user_events_by_type(
                db=db,
                current_user=current_user,
                event_type=EventTypes.PIN_SAVED,
            ),
            "searches_performed": EventService.count_user_events_by_type(
                db=db,
                current_user=current_user,
                event_type=EventTypes.SEARCH_PERFORMED,
            ),
            "pins_viewed": EventService.count_user_events_by_type(
                db=db,
                current_user=current_user,
                event_type=EventTypes.PIN_VIEWED,
            ),
        }