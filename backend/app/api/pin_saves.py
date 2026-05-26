from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_user
from app.db.database import get_db
from app.models.user import User
from app.schemas.pin_save import (
    PinSaveCreateRequest,
    PinSaveDeleteResponse,
    PinSaveListResponse,
    PinSaveSingleResponse,
)
from app.services.pin_save_service import PinSaveService


router = APIRouter(
    tags=["Pin Saves"],
)


@router.post(
    "/pin-saves",
    response_model=PinSaveSingleResponse,
    status_code=status.HTTP_201_CREATED,
)
def save_pin_to_board(
    request: PinSaveCreateRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    pin_save = PinSaveService.save_pin_to_board(
        db=db,
        current_user=current_user,
        request=request,
    )

    return {
        "status": "success",
        "message": "Pin saved to board successfully",
        "data": pin_save,
    }


@router.get(
    "/pin-saves/my",
    response_model=PinSaveListResponse,
)
def get_my_saved_pins(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    saved_pins = PinSaveService.get_my_saved_pins(
        db=db,
        current_user=current_user,
    )

    return {
        "status": "success",
        "message": "Saved pins retrieved successfully",
        "data": saved_pins,
    }


@router.get(
    "/boards/{board_id}/pins",
    response_model=PinSaveListResponse,
)
def get_saved_pins_for_board(
    board_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    saved_pins = PinSaveService.get_saved_pins_for_board(
        db=db,
        current_user=current_user,
        board_id=board_id,
    )

    return {
        "status": "success",
        "message": "Board pins retrieved successfully",
        "data": saved_pins,
    }


@router.delete(
    "/pin-saves/{pin_save_id}",
    response_model=PinSaveDeleteResponse,
)
def delete_pin_save(
    pin_save_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    PinSaveService.delete_pin_save(
        db=db,
        current_user=current_user,
        pin_save_id=pin_save_id,
    )

    return {
        "status": "success",
        "message": "Saved pin removed successfully",
        "data": {
            "pin_save_id": pin_save_id,
        },
    }