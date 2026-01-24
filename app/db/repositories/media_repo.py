from typing import List
from bson import ObjectId
from app.db.mongodb import get_db


class MediaRepo:
    def __init__(self):
        self._db = get_db()
        self._col = self._db.get_collection("media")

    async def insert(self, doc: dict) -> str:
        res = await self._col.insert_one(doc)
        return str(res.inserted_id)

    async def list_all(self) -> List[dict]:
        cursor = self._col.find({}).sort("created_at", -1)
        items = []
        async for d in cursor:
            d["id"] = str(d.get("_id"))
            d.pop("_id", None)
            items.append(d)
        return items

    async def find(self, _id: str) -> dict | None:
        doc = await self._col.find_one({"_id": ObjectId(_id)})
        if doc:
            doc["id"] = str(doc.get("_id"))
            doc.pop("_id", None)
        return doc

    async def delete(self, _id: str) -> bool:
        res = await self._col.delete_one({"_id": ObjectId(_id)})
        return res.deleted_count == 1
