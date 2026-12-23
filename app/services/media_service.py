"""Lógica de negocio de los archivos multimedia."""

import os

from app.core.errors import FileTooLarge, UnsupportedMediaType
from app.core.settings import MAX_FILE_SIZE, MEDIA_DIR
from app.db.repositories.media_repo import MediaRepo
from app.models.media_model import MediaModel
from app.utils.file_handler import delete_file, save_file_bytes
from app.utils.validators import detect_content_type, validate_file_type


class MediaService:
    def __init__(self, repo=None, media_dir: str = MEDIA_DIR, max_size: int = MAX_FILE_SIZE):
        self.repo = repo if repo is not None else MediaRepo()
        self.media_dir = media_dir
        self.max_size = max_size

    async def upload_media(self, upload_file) -> dict:
        """Valida, guarda el archivo en disco y registra sus datos.

        Lanza `FileTooLarge` o `UnsupportedMediaType` si no cumple las reglas.
        """
        # Se lee un byte de más para detectar archivos grandes sin cargarlos enteros.
        content = await upload_file.read(self.max_size + 1)
        if len(content) > self.max_size:
            raise FileTooLarge(f"El archivo supera el máximo de {self.max_size} bytes")

        content_type = detect_content_type(content[:16])
        if content_type is None or not validate_file_type(content_type):
            raise UnsupportedMediaType("Solo se permiten imágenes JPEG, PNG, WebP y videos MP4 o MOV")

        dest_path = save_file_bytes(content, content_type, self.media_dir)
        doc = MediaModel(
            filename=os.path.basename(dest_path),
            content_type=content_type,
            size=len(content),
            path=dest_path,
        )
        result = dict(doc)
        result["id"] = await self.repo.insert(doc)
        return result

    async def list_media(self, limit: int = 100, skip: int = 0) -> list[dict]:
        return await self.repo.list_all(limit=limit, skip=skip)

    async def delete_media(self, item_id: str) -> bool:
        """Borra el registro y su archivo. `False` si el id no existe."""
        item = await self.repo.find(item_id)
        if not item:
            return False
        delete_file(item.get("path"), self.media_dir)
        return await self.repo.delete(item_id)
