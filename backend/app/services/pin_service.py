from fastapi import HTTPException, UploadFile, status
from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.models.pin import Pin
from app.models.user import User
from app.schemas.pin import PinCreateRequest, PinUpdateRequest
from app.services.event_service import EventService, EventTypes
from app.services.storage.storage_service import StorageService


class PinService:
    @staticmethod
    def create_pin(
        db: Session,
        current_user: User,
        request: PinCreateRequest,
    ) -> Pin:
        pin = Pin(
            creator_id=current_user.id,
            title=request.title,
            description=request.description,
            image_url=request.image_url,
            source_url=request.source_url,
            tags=request.tags,
        )

        db.add(pin)
        db.flush()

        EventService.create_event(
            db=db,
            current_user=current_user,
            event_type=EventTypes.PIN_CREATED,
            pin_id=pin.id,
            metadata={
                "title": pin.title,
                "tags": pin.tags,
            },
            commit=False,
        )

        db.commit()
        db.refresh(pin)

        return pin

    @staticmethod
    def get_all_pins(
        db: Session,
        search: str | None = None,
        tag: str | None = None,
        limit: int = 50,
        offset: int = 0,
        current_user: User | None = None,
    ) -> list[Pin]:
        query = db.query(Pin)

        if search:
            search_pattern = f"%{search}%"
            query = query.filter(
                or_(
                    Pin.title.ilike(search_pattern),
                    Pin.description.ilike(search_pattern),
                    Pin.tags.ilike(search_pattern),
                )
            )

        if tag:
            tag_pattern = f"%{tag}%"
            query = query.filter(Pin.tags.ilike(tag_pattern))

        pins = (
            query
            .order_by(Pin.created_at.desc())
            .offset(offset)
            .limit(limit)
            .all()
        )

        if current_user and (search or tag):
            EventService.create_event(
                db=db,
                current_user=current_user,
                event_type=EventTypes.SEARCH_PERFORMED,
                metadata={
                    "search": search,
                    "tag": tag,
                    "result_count": len(pins),
                },
            )

        return pins

    @staticmethod
    def get_my_pins(
        db: Session,
        current_user: User,
    ) -> list[Pin]:
        return (
            db.query(Pin)
            .filter(Pin.creator_id == current_user.id)
            .order_by(Pin.created_at.desc())
            .all()
        )

    @staticmethod
    def get_pin_by_id(
        db: Session,
        pin_id: int,
        current_user: User | None = None,
    ) -> Pin:
        pin = db.query(Pin).filter(Pin.id == pin_id).first()

        if pin is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Pin not found.",
            )

        if current_user:
            EventService.create_event(
                db=db,
                current_user=current_user,
                event_type=EventTypes.PIN_VIEWED,
                pin_id=pin.id,
                metadata={
                    "title": pin.title,
                    "tags": pin.tags,
                },
            )

        return pin

    @staticmethod
    def get_my_pin_by_id(
        db: Session,
        current_user: User,
        pin_id: int,
    ) -> Pin:
        pin = (
            db.query(Pin)
            .filter(
                Pin.id == pin_id,
                Pin.creator_id == current_user.id,
            )
            .first()
        )

        if pin is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Pin not found.",
            )

        return pin

    @staticmethod
    def update_pin(
        db: Session,
        current_user: User,
        pin_id: int,
        request: PinUpdateRequest,
    ) -> Pin:
        pin = PinService.get_my_pin_by_id(
            db=db,
            current_user=current_user,
            pin_id=pin_id,
        )

        update_data = request.model_dump(exclude_unset=True)

        if "title" in update_data:
            pin.title = update_data["title"]

        if "description" in update_data:
            pin.description = update_data["description"]

        if "image_url" in update_data:
            pin.image_url = update_data["image_url"]

        if "source_url" in update_data:
            pin.source_url = update_data["source_url"]

        if "tags" in update_data:
            pin.tags = update_data["tags"]

        db.commit()
        db.refresh(pin)

        return pin

    @staticmethod
    async def upload_pin_image(
        db: Session,
        current_user: User,
        pin_id: int,
        file: UploadFile,
    ) -> Pin:
        pin = PinService.get_my_pin_by_id(
            db=db,
            current_user=current_user,
            pin_id=pin_id,
        )

        image_url = await StorageService.save_pin_image(file=file)

        pin.image_url = image_url

        EventService.create_event(
            db=db,
            current_user=current_user,
            event_type="PIN_IMAGE_UPLOADED",
            pin_id=pin.id,
            metadata={
                "image_url": image_url,
                "title": pin.title,
            },
            commit=False,
        )

        db.commit()
        db.refresh(pin)

        return pin

    @staticmethod
    def delete_pin(
        db: Session,
        current_user: User,
        pin_id: int,
    ) -> None:
        pin = PinService.get_my_pin_by_id(
            db=db,
            current_user=current_user,
            pin_id=pin_id,
        )

        db.delete(pin)
        db.commit()