import uuid
from pathlib import Path

import boto3
from botocore.exceptions import BotoCoreError, ClientError
from fastapi import HTTPException, UploadFile, status

from app.core.config import settings


class S3StorageService:
    ALLOWED_CONTENT_TYPES = {
        "image/jpeg": ".jpg",
        "image/png": ".png",
        "image/webp": ".webp",
        "image/gif": ".gif",
    }

    MAX_FILE_SIZE_BYTES = 5 * 1024 * 1024  # 5 MB

    @staticmethod
    def _validate_s3_settings() -> None:
        if not settings.aws_s3_bucket_name:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="AWS_S3_BUCKET_NAME is not configured.",
            )

        if not settings.aws_access_key_id or not settings.aws_secret_access_key:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="AWS credentials are not configured.",
            )

    @staticmethod
    def _get_client():
        S3StorageService._validate_s3_settings()

        return boto3.client(
            "s3",
            aws_access_key_id=settings.aws_access_key_id,
            aws_secret_access_key=settings.aws_secret_access_key,
            region_name=settings.aws_region,
        )

    @staticmethod
    async def save_pin_image(file: UploadFile) -> str:
        if file.content_type not in S3StorageService.ALLOWED_CONTENT_TYPES:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Only JPEG, PNG, WEBP, and GIF images are allowed.",
            )

        file_bytes = await file.read()

        if len(file_bytes) > S3StorageService.MAX_FILE_SIZE_BYTES:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Image file size must be 5 MB or less.",
            )

        extension = S3StorageService.ALLOWED_CONTENT_TYPES[file.content_type]
        filename = f"{uuid.uuid4().hex}{extension}"

        object_key = f"pins/{filename}"

        s3_client = S3StorageService._get_client()

        try:
            s3_client.put_object(
                Bucket=settings.aws_s3_bucket_name,
                Key=object_key,
                Body=file_bytes,
                ContentType=file.content_type,
            )
        except (BotoCoreError, ClientError) as exc:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Failed to upload image to S3: {str(exc)}",
            )

        if settings.aws_s3_public_base_url:
            return f"{settings.aws_s3_public_base_url.rstrip('/')}/{object_key}"

        return (
            f"https://{settings.aws_s3_bucket_name}.s3."
            f"{settings.aws_region}.amazonaws.com/{object_key}"
        )