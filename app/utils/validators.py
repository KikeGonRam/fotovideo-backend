from app.core.settings import ALLOWED_IMAGE_TYPES, ALLOWED_VIDEO_TYPES, MAX_FILE_SIZE


def validate_file_type(content_type: str) -> bool:
    if content_type.startswith("image"):
        return content_type in ALLOWED_IMAGE_TYPES
    if content_type.startswith("video"):
        return content_type in ALLOWED_VIDEO_TYPES
    return False


def validate_file_size(size: int) -> bool:
    return size <= MAX_FILE_SIZE
