from fastapi import HTTPException, UploadFile, status

from app.core.config import settings
from app.services.storage.local_storage_service import LocalStorageService
from app.services.storage.s3_storage_service import S3StorageService


class StorageService:
    @staticmethod
    async def save_pin_image(file: UploadFile) -> str:
        provider = settings.storage_provider.lower().strip()

        if provider == "local":
            return await LocalStorageService.save_pin_image(file=file)

        if provider == "s3":
            return await S3StorageService.save_pin_image(file=file)

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Unsupported storage provider: {settings.storage_provider}",
        )