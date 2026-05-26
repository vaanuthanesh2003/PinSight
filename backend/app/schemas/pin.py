from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class PinCreateRequest(BaseModel):
    title: str = Field(
        min_length=1,
        max_length=180,
        examples=["Modern living room design"],
    )
    description: str | None = Field(
        default=None,
        max_length=2000,
        examples=["A cozy modern living room with neutral colors."],
    )
    image_url: str | None = Field(
        default=None,
        max_length=1000,
        examples=["https://example.com/image.jpg"],
    )
    source_url: str | None = Field(
        default=None,
        max_length=1000,
        examples=["https://example.com/article"],
    )
    tags: str | None = Field(
        default=None,
        max_length=500,
        examples=["home,design,livingroom"],
    )


class PinUpdateRequest(BaseModel):
    title: str | None = Field(
        default=None,
        min_length=1,
        max_length=180,
        examples=["Updated pin title"],
    )
    description: str | None = Field(
        default=None,
        max_length=2000,
        examples=["Updated pin description."],
    )
    image_url: str | None = Field(
        default=None,
        max_length=1000,
        examples=["https://example.com/new-image.jpg"],
    )
    source_url: str | None = Field(
        default=None,
        max_length=1000,
        examples=["https://example.com/new-source"],
    )
    tags: str | None = Field(
        default=None,
        max_length=500,
        examples=["travel,nature,ideas"],
    )


class PinResponse(BaseModel):
    id: int
    creator_id: int
    title: str
    description: str | None = None
    image_url: str | None = None
    source_url: str | None = None
    tags: str | None = None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class PinSingleResponse(BaseModel):
    status: str
    message: str
    data: PinResponse


class PinListResponse(BaseModel):
    status: str
    message: str
    data: list[PinResponse]


class PinDeleteResponse(BaseModel):
    status: str
    message: str
    data: dict