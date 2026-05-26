from pydantic import BaseModel

from app.schemas.pin import PinResponse


class RecommendationReason(BaseModel):
    matched_tags: list[str]
    score: int


class RecommendedPinResponse(BaseModel):
    pin: PinResponse
    reason: RecommendationReason


class RecommendationListResponse(BaseModel):
    status: str
    message: str
    data: list[RecommendedPinResponse]


class PopularPinResponse(BaseModel):
    pin: PinResponse
    save_count: int


class PopularPinListResponse(BaseModel):
    status: str
    message: str
    data: list[PopularPinResponse]