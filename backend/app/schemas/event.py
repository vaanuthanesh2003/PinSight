from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict, Field


class EventCreateRequest(BaseModel):
    event_type: str = Field(
        min_length=1,
        max_length=80,
        examples=["PIN_VIEWED"],
    )
    pin_id: int | None = Field(
        default=None,
        examples=[1],
    )
    board_id: int | None = Field(
        default=None,
        examples=[1],
    )
    metadata: dict[str, Any] | None = Field(
        default=None,
        examples=[{"source": "home_feed"}],
    )


class EventResponse(BaseModel):
    id: int
    user_id: int | None = None
    event_type: str
    pin_id: int | None = None
    board_id: int | None = None
    metadata_json: str | None = None
    occurred_at: datetime

    model_config = ConfigDict(from_attributes=True)


class EventSingleResponse(BaseModel):
    status: str
    message: str
    data: EventResponse


class EventListResponse(BaseModel):
    status: str
    message: str
    data: list[EventResponse]


class AnalyticsSummaryData(BaseModel):
    total_events: int
    boards_created: int
    pins_created: int
    pins_saved: int
    searches_performed: int
    pins_viewed: int


class AnalyticsSummaryResponse(BaseModel):
    status: str
    message: str
    data: AnalyticsSummaryData