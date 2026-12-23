"""Elimina documentos de fixtures de la colección `media`.

Usar tras las pruebas para dejar la BD limpia.
"""

import asyncio
import os

from motor.motor_asyncio import AsyncIOMotorClient

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
DATABASE_NAME = os.getenv("DATABASE_NAME", "fv_media")


async def teardown():
    client = AsyncIOMotorClient(MONGO_URI)
    db = client[DATABASE_NAME]
    col = db.get_collection("media")
    res = await col.delete_many({"fixture": True})
    print(f"Deleted fixtures count: {res.deleted_count}")


if __name__ == "__main__":
    asyncio.run(teardown())
