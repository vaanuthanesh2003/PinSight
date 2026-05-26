import uuid
from pathlib import Path

from fastapi import HTTPException, UploadFile, status

from app.core.config import settings


class LocalStorageService:
    ALLOWED_CONTENT_TYPES = {
        "image/jpeg": ".jpg",
        "image/png": ".png",
        "image/webp": ".webp",
        "image/gif": ".gif",
    }

    MAX_FILE_SIZE_BYTES = 5 * 1024 * 1024  # 5 MB

    @staticmethod
    async def save_pin_image(file: UploadFile) -> str:
        if file.content_type not in LocalStorageService.ALLOWED_CONTENT_TYPES:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Only JPEG, PNG, WEBP, and GIF images are allowed.",
            )

        file_bytes = await file.read()

        if len(file_bytes) > LocalStorageService.MAX_FILE_SIZE_BYTES:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Image file size must be 5 MB or less.",
            )

        extension = LocalStorageService.ALLOWED_CONTENT_TYPES[file.content_type]
        filename = f"{uuid.uuid4().hex}{extension}"

        upload_root = Path(settings.upload_dir)
        pin_upload_dir = upload_root / "pins"
        pin_upload_dir.mkdir(parents=True, exist_ok=True)

        file_path = pin_upload_dir / filename

        with open(file_path, "wb") as output_file:
            output_file.write(file_bytes)

        return f"{settings.public_base_url.rstrip('/')}/uploads/pins/{filename}"