from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.database import Base


class PinSave(Base):
    __tablename__ = "pin_saves"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    pin_id: Mapped[int] = mapped_column(
        ForeignKey("pins.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    board_id: Mapped[int] = mapped_column(
        ForeignKey("boards.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    saved_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )

    user = relationship(
        "User",
        back_populates="pin_saves",
    )

    pin = relationship(
        "Pin",
        back_populates="saves",
    )

    board = relationship(
        "Board",
        back_populates="saved_pins",
    )

    __table_args__ = (
        UniqueConstraint(
            "user_id",
            "pin_id",
            "board_id",
            name="uq_user_pin_board_save",
        ),
    )