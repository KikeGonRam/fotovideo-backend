"""Validaciones de los archivos subidos.

El tipo declarado por el cliente (`Content-Type`) no es de fiar, así que el tipo
real se deduce de los primeros bytes del archivo ("firma" o magic number).
"""

from app.core.settings import ALLOWED_IMAGE_TYPES, ALLOWED_VIDEO_TYPES, MAX_FILE_SIZE

# Extensión con la que se guarda cada tipo permitido.
EXTENSIONS = {
    "image/jpeg": ".jpg",
    "image/png": ".png",
    "image/webp": ".webp",
    "video/mp4": ".mp4",
    "video/quicktime": ".mov",
}


def validate_file_type(content_type: str) -> bool:
    """Indica si el tipo MIME está en la lista de imágenes o videos permitidos."""
    if content_type.startswith("image"):
        return content_type in ALLOWED_IMAGE_TYPES
    if content_type.startswith("video"):
        return content_type in ALLOWED_VIDEO_TYPES
    return False


def validate_file_size(size: int, max_size: int = MAX_FILE_SIZE) -> bool:
    """Indica si el tamaño en bytes no supera el máximo."""
    return size <= max_size


def detect_content_type(head: bytes) -> str | None:
    """Deduce el tipo MIME a partir de los primeros bytes; `None` si no se reconoce."""
    if head.startswith(b"\xff\xd8\xff"):
        return "image/jpeg"
    if head.startswith(b"\x89PNG\r\n\x1a\n"):
        return "image/png"
    if head[:4] == b"RIFF" and head[8:12] == b"WEBP":
        return "image/webp"
    if head[4:8] == b"ftyp":
        # La "marca" del contenedor distingue QuickTime (.mov) del resto de MP4.
        return "video/quicktime" if head[8:12] == b"qt  " else "video/mp4"
    return None
