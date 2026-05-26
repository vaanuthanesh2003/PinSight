from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, joinedload

from app.models.board import Board
from app.models.pin import Pin
from app.models.pin_save import PinSave
from app.models.user import User
from app.schemas.pin_save import PinSaveCreateRequest
from app.services.event_service import EventService, EventTypes


class PinSaveService:
    @staticmethod
    def save_pin_to_board(
        db: Session,
        current_user: User,
        request: PinSaveCreateRequest,
    ) -> PinSave:
        pin = db.query(Pin).filter(Pin.id == request.pin_id).first()

        if pin is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Pin not found.",
            )

        board = (
            db.query(Board)
            .filter(
                Board.id == request.board_id,
                Board.owner_id == current_user.id,
            )
            .first()
        )

        if board is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Board not found.",
            )

        existing_save = (
            db.query(PinSave)
            .filter(
                PinSave.user_id == current_user.id,
                PinSave.pin_id == request.pin_id,
                PinSave.board_id == request.board_id,
            )
            .first()
        )

        if existing_save:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="This pin is already saved to this board.",
            )

        pin_save = PinSave(
            user_id=current_user.id,
            pin_id=request.pin_id,
            board_id=request.board_id,
        )

        db.add(pin_save)
        db.flush()

        EventService.create_event(
            db=db,
            current_user=current_user,
            event_type=EventTypes.PIN_SAVED,
            pin_id=request.pin_id,
            board_id=request.board_id,
            metadata={
                "pin_title": pin.title,
                "board_name": board.name,
            },
            commit=False,
        )

        try:
            db.commit()
        except IntegrityError:
            db.rollback()
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="This pin is already saved to this board.",
            )

        db.refresh(pin_save)

        return pin_save

    @staticmethod
    def get_my_saved_pins(
        db: Session,
        current_user: User,
    ) -> list[PinSave]:
        return (
            db.query(PinSave)
            .options(joinedload(PinSave.pin))
            .filter(PinSave.user_id == current_user.id)
            .order_by(PinSave.saved_at.desc())
            .all()
        )

    @staticmethod
    def get_saved_pins_for_board(
        db: Session,
        current_user: User,
        board_id: int,
    ) -> list[PinSave]:
        board = (
            db.query(Board)
            .filter(
                Board.id == board_id,
                Board.owner_id == current_user.id,
            )
            .first()
        )

        if board is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Board not found.",
            )

        return (
            db.query(PinSave)
            .options(joinedload(PinSave.pin))
            .filter(
                PinSave.user_id == current_user.id,
                PinSave.board_id == board_id,
            )
            .order_by(PinSave.saved_at.desc())
            .all()
        )

    @staticmethod
    def delete_pin_save(
        db: Session,
        current_user: User,
        pin_save_id: int,
    ) -> None:
        pin_save = (
            db.query(PinSave)
            .filter(
                PinSave.id == pin_save_id,
                PinSave.user_id == current_user.id,
            )
            .first()
        )

        if pin_save is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Saved pin not found.",
            )

        db.delete(pin_save)
        db.commit()