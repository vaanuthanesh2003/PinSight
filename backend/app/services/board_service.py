from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.board import Board
from app.models.user import User
from app.schemas.board import BoardCreateRequest, BoardUpdateRequest
from app.services.event_service import EventService, EventTypes


class BoardService:
    @staticmethod
    def create_board(
        db: Session,
        current_user: User,
        request: BoardCreateRequest,
    ) -> Board:
        board = Board(
            owner_id=current_user.id,
            name=request.name,
            description=request.description,
            visibility=request.visibility.upper(),
        )

        db.add(board)
        db.flush()

        EventService.create_event(
            db=db,
            current_user=current_user,
            event_type=EventTypes.BOARD_CREATED,
            board_id=board.id,
            metadata={
                "board_name": board.name,
                "visibility": board.visibility,
            },
            commit=False,
        )

        db.commit()
        db.refresh(board)

        return board

    @staticmethod
    def get_my_boards(
        db: Session,
        current_user: User,
    ) -> list[Board]:
        return (
            db.query(Board)
            .filter(Board.owner_id == current_user.id)
            .order_by(Board.created_at.desc())
            .all()
        )

    @staticmethod
    def get_my_board_by_id(
        db: Session,
        current_user: User,
        board_id: int,
    ) -> Board:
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

        return board

    @staticmethod
    def update_board(
        db: Session,
        current_user: User,
        board_id: int,
        request: BoardUpdateRequest,
    ) -> Board:
        board = BoardService.get_my_board_by_id(
            db=db,
            current_user=current_user,
            board_id=board_id,
        )

        update_data = request.model_dump(exclude_unset=True)

        if "name" in update_data:
            board.name = update_data["name"]

        if "description" in update_data:
            board.description = update_data["description"]

        if "visibility" in update_data and update_data["visibility"] is not None:
            board.visibility = update_data["visibility"].upper()

        db.commit()
        db.refresh(board)

        return board

    @staticmethod
    def delete_board(
        db: Session,
        current_user: User,
        board_id: int,
    ) -> None:
        board = BoardService.get_my_board_by_id(
            db=db,
            current_user=current_user,
            board_id=board_id,
        )

        db.delete(board)
        db.commit()