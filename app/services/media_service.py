import os
from app.utils.file_handler import save_file_bytes, delete_file
from app.db.repositories.media_repo import MediaRepo
from app.models.media_model import MediaModel


class MediaService:
    def __init__(self):
        self.repo = MediaRepo()

    async def upload_media(self, upload_file) -> dict:
        content = await upload_file.read()
        size = len(content)
        content_type = upload_file.content_type or ""
        dest_path = save_file_bytes(
            content,
            upload_file.filename,
            content_type,
        )
        filename = os.path.basename(dest_path)
        doc = MediaModel(
            filename=filename,
            content_type=upload_file.content_type,
            size=size,
            path=dest_path,
        )
        _id = await self.repo.insert(doc)
        result = dict(doc)
        result["id"] = _id
        return result

    async def list_media(self):
        return await self.repo.list_all()

    async def delete_media(self, item_id: str) -> bool:
        item = await self.repo.find(item_id)
        if not item:
            return False
        try:
            delete_file(item.get("path"))
        except Exception:
            pass
        return await self.repo.delete(item_id)
