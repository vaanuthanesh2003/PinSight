from fastapi import APIRouter, Depends, File, Query, UploadFile, status
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_user, get_optional_current_user
from app.db.database import get_db
from app.models.user import User
from app.schemas.pin import (
    PinCreateRequest,
    PinDeleteResponse,
    PinListResponse,
    PinSingleResponse,
    PinUpdateRequest,
)
from app.services.pin_service import PinService


router = APIRouter(
    prefix="/pins",
    tags=["Pins"],
)


@router.post(
    "",
    response_model=PinSingleResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_pin(
    request: PinCreateRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    pin = PinService.create_pin(
        db=db,
        current_user=current_user,
        request=request,
    )

    return {
        "status": "success",
        "message": "Pin created successfully",
        "data": pin,
    }


@router.get(
    "",
    response_model=PinListResponse,
)
def get_all_pins(
    search: str | None = Query(default=None),
    tag: str | None = Query(default=None),
    limit: int = Query(default=50, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db),
    current_user: User | None = Depends(get_optional_current_user),
):
    pins = PinService.get_all_pins(
        db=db,
        search=search,
        tag=tag,
        limit=limit,
        offset=offset,
        current_user=current_user,
    )

    return {
        "status": "success",
        "message": "Pins retrieved successfully",
        "data": pins,
    }


@router.get(
    "/my",
    response_model=PinListResponse,
)
def get_my_pins(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    pins = PinService.get_my_pins(
        db=db,
        current_user=current_user,
    )

    return {
        "status": "success",
        "message": "My pins retrieved successfully",
        "data": pins,
    }


@router.get(
    "/{pin_id}",
    response_model=PinSingleResponse,
)
def get_pin(
    pin_id: int,
    db: Session = Depends(get_db),
    current_user: User | None = Depends(get_optional_current_user),
):
    pin = PinService.get_pin_by_id(
        db=db,
        pin_id=pin_id,
        current_user=current_user,
    )

    return {
        "status": "success",
        "message": "Pin retrieved successfully",
        "data": pin,
    }


@router.patch(
    "/{pin_id}",
    response_model=PinSingleResponse,
)
def update_pin(
    pin_id: int,
    request: PinUpdateRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    pin = PinService.update_pin(
        db=db,
        current_user=current_user,
        pin_id=pin_id,
        request=request,
    )

    return {
        "status": "success",
        "message": "Pin updated successfully",
        "data": pin,
    }


@router.post(
    "/{pin_id}/image",
    response_model=PinSingleResponse,
)
async def upload_pin_image(
    pin_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    pin = await PinService.upload_pin_image(
        db=db,
        current_user=current_user,
        pin_id=pin_id,
        file=file,
    )

    return {
        "status": "success",
        "message": "Pin image uploaded successfully",
        "data": pin,
    }


@router.delete(
    "/{pin_id}",
    response_model=PinDeleteResponse,
)
def delete_pin(
    pin_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    PinService.delete_pin(
        db=db,
        current_user=current_user,
        pin_id=pin_id,
    )

    return {
        "status": "success",
        "message": "Pin deleted successfully",
        "data": {
            "pin_id": pin_id,
        },
    }