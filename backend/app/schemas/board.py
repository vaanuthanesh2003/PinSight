from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class BoardCreateRequest(BaseModel):
    name: str = Field(
        min_length=1,
        max_length=120,
        examples=["Travel Ideas"],
    )
    description: str | None = Field(
        default=None,
        max_length=1000,
        examples=["Places I want to visit someday."],
    )
    visibility: str = Field(
        default="PRIVATE",
        max_length=30,
        examples=["PRIVATE"],
    )


class BoardUpdateRequest(BaseModel):
    name: str | None = Field(
        default=None,
        min_length=1,
        max_length=120,
        examples=["Updated Travel Ideas"],
    )
    description: str | None = Field(
        default=None,
        max_length=1000,
        examples=["Updated board description."],
    )
    visibility: str | None = Field(
        default=None,
        max_length=30,
        examples=["PUBLIC"],
    )


class BoardResponse(BaseModel):
    id: int
    owner_id: int
    name: str
    description: str | None = None
    visibility: str
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class BoardSingleResponse(BaseModel):
    status: str
    message: str
    data: BoardResponse


class BoardListResponse(BaseModel):
    status: str
    message: str
    data: list[BoardResponse]


class BoardDeleteResponse(BaseModel):
    status: str
    message: str
    data: dict