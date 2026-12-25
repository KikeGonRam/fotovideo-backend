"""Carga fixtures de ejemplo en la colección `media`.

Inserta documentos marcados con `fixture: True` y reemplaza los previos.
Usar en CI antes de ejecutar pruebas para garantizar datos conocidos.
"""

import asyncio
import os
from datetime import UTC, datetime

from motor.motor_asyncio import AsyncIOMotorClient

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
DATABASE_NAME = os.getenv("DATABASE_NAME", "fv_media")


async def load_fixtures():
    client = AsyncIOMotorClient(MONGO_URI)
    db = client[DATABASE_NAME]
    col = db.get_collection("media")

    # remove previous fixtures
    await col.delete_many({"fixture": True})

    fixtures = [
        {
            "filename": "fixture1.jpg",
            "content_type": "image/jpeg",
            "size": 1024,
            "path": "media/images/fixture1.jpg",
            "created_at": datetime.now(UTC),
            "fixture": True,
        },
        {
            "filename": "fixture2.mp4",
            "content_type": "video/mp4",
            "size": 2048,
            "path": "media/videos/fixture2.mp4",
            "created_at": datetime.now(UTC),
            "fixture": True,
        },
    ]

    res = await col.insert_many(fixtures)
    print(f"Inserted fixtures: {res.inserted_ids}")


if __name__ == "__main__":
    asyncio.run(load_fixtures())
