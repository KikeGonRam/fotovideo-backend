"""Acceso a la colección `media` de MongoDB."""

from bson import ObjectId

from app.db.mongodb import get_db


def _serialize(doc: dict) -> dict:
    """Cambia `_id` (ObjectId) por `id` (texto)."""
    doc = dict(doc)
    doc["id"] = str(doc.pop("_id"))
    return doc


class MediaRepo:
    def __init__(self, collection=None):
        # `collection` permite inyectar otra colección (pruebas de integración).
        self._col = collection if collection is not None else get_db().get_collection("media")

    async def insert(self, doc: dict) -> str:
        res = await self._col.insert_one(doc)
        return str(res.inserted_id)

    async def list_all(self, limit: int = 100, skip: int = 0) -> list[dict]:
        cursor = self._col.find({}).sort("created_at", -1).skip(skip).limit(limit)
        return [_serialize(d) async for d in cursor]

    async def find(self, _id: str) -> dict | None:
        if not ObjectId.is_valid(_id):
            return None
        doc = await self._col.find_one({"_id": ObjectId(_id)})
        return _serialize(doc) if doc else None

    async def delete(self, _id: str) -> bool:
        if not ObjectId.is_valid(_id):
            return False
        res = await self._col.delete_one({"_id": ObjectId(_id)})
        return res.deleted_count == 1
