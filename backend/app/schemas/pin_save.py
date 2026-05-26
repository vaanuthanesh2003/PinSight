from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.pin import PinResponse


class PinSaveCreateRequest(BaseModel):
    pin_id: int = Field(
        gt=0,
        examples=[1],
    )
    board_id: int = Field(
        gt=0,
        examples=[1],
    )


class PinSaveResponse(BaseModel):
    id: int
    user_id: int
    pin_id: int
    board_id: int
    saved_at: datetime

    model_config = ConfigDict(from_attributes=True)


class SavedPinWithPinResponse(BaseModel):
    id: int
    user_id: int
    pin_id: int
    board_id: int
    saved_at: datetime
    pin: PinResponse

    model_config = ConfigDict(from_attributes=True)


class PinSaveSingleResponse(BaseModel):
    status: str
    message: str
    data: PinSaveResponse


class PinSaveListResponse(BaseModel):
    status: str
    message: str
    data: list[SavedPinWithPinResponse]


class PinSaveDeleteResponse(BaseModel):
    status: str
    message: str
    data: dict