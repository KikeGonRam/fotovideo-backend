"""Pruebas contra un MongoDB real. Se omiten si no hay uno en `MONGO_URI`."""

import asyncio
import os
from uuid import uuid4

import pytest
from motor.motor_asyncio import AsyncIOMotorClient

from app.db.repositories.media_repo import MediaRepo
from app.models.media_model import MediaModel

URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")


def mongo_available() -> bool:
    async def ping():
        client = AsyncIOMotorClient(URI, serverSelectionTimeoutMS=800)
        try:
            await client.admin.command("ping")
            return True
        except Exception:
            return False
        finally:
            client.close()

    return asyncio.run(ping())


pytestmark = pytest.mark.skipif(not mongo_available(), reason="No hay MongoDB disponible")


def run_with_repo(scenario):
    """Ejecuta `scenario(repo)` con una base de datos temporal que se borra al final."""

    async def main():
        client = AsyncIOMotorClient(URI)
        db_name = f"fv_test_{uuid4().hex[:8]}"
        try:
            return await scenario(MediaRepo(client[db_name].get_collection("media")))
        finally:
            await client.drop_database(db_name)
            client.close()

    return asyncio.run(main())


def test_insert_find_list_and_delete():
    async def scenario(repo):
        first = await repo.insert(MediaModel("a.png", "image/png", 1, "media/images/a.png"))
        second = await repo.insert(MediaModel("b.png", "image/png", 2, "media/images/b.png"))

        assert (await repo.find(first))["filename"] == "a.png"
        listed = await repo.list_all()
        assert [d["id"] for d in listed] == [second, first]  # más reciente primero
        assert len(await repo.list_all(limit=1, skip=1)) == 1

        assert await repo.delete(first) is True
        assert await repo.delete(first) is False
        assert await repo.find(first) is None

    run_with_repo(scenario)


def test_malformed_ids_do_not_raise():
    async def scenario(repo):
        assert await repo.find("no-valido") is None
        assert await repo.delete("no-valido") is False

    run_with_repo(scenario)
