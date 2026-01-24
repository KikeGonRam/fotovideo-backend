from datetime import timedelta
from app.core.config import get_env

MONGO_URI = get_env("MONGO_URI", "mongodb://localhost:27017")
DATABASE_NAME = get_env("DATABASE_NAME", "fv_media")
MEDIA_DIR = get_env("MEDIA_DIR", "media")
MAX_FILE_SIZE = int(get_env("MAX_FILE_SIZE", "10485760"))  # 10MB default
ALLOWED_IMAGE_TYPES = ["image/jpeg", "image/png", "image/webp"]
ALLOWED_VIDEO_TYPES = ["video/mp4", "video/quicktime"]
