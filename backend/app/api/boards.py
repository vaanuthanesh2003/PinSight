from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.api.dependencies import get_current_user
from app.db.database import get_db
from app.models.user import User
from app.schemas.board import (
    BoardCreateRequest,
    BoardDeleteResponse,
    BoardListResponse,
    BoardSingleResponse,
    BoardUpdateRequest,
)
from app.services.board_service import BoardService


router = APIRouter(
    prefix="/boards",
    tags=["Boards"],
)


@router.post(
    "",
    response_model=BoardSingleResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_board(
    request: BoardCreateRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    board = BoardService.create_board(
        db=db,
        current_user=current_user,
        request=request,
    )

    return {
        "status": "success",
        "message": "Board created successfully",
        "data": board,
    }


@router.get(
    "",
    response_model=BoardListResponse,
)
def get_my_boards(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    boards = BoardService.get_my_boards(
        db=db,
        current_user=current_user,
    )

    return {
        "status": "success",
        "message": "Boards retrieved successfully",
        "data": boards,
    }


@router.get(
    "/{board_id}",
    response_model=BoardSingleResponse,
)
def get_my_board(
    board_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    board = BoardService.get_my_board_by_id(
        db=db,
        current_user=current_user,
        board_id=board_id,
    )

    return {
        "status": "success",
        "message": "Board retrieved successfully",
        "data": board,
    }


@router.patch(
    "/{board_id}",
    response_model=BoardSingleResponse,
)
def update_board(
    board_id: int,
    request: BoardUpdateRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    board = BoardService.update_board(
        db=db,
        current_user=current_user,
        board_id=board_id,
        request=request,
    )

    return {
        "status": "success",
        "message": "Board updated successfully",
        "data": board,
    }


@router.delete(
    "/{board_id}",
    response_model=BoardDeleteResponse,
)
def delete_board(
    board_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    BoardService.delete_board(
        db=db,
        current_user=current_user,
        board_id=board_id,
    )

    return {
        "status": "success",
        "message": "Board deleted successfully",
        "data": {
            "board_id": board_id,
        },
    }