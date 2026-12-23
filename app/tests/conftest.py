"""Fixtures compartidos: una API con repositorio en memoria y carpeta temporal."""

import pytest
from bson import ObjectId
from fastapi.testclient import TestClient

from app.api.v1.routes.media import get_media_service
from app.main import app
from app.services.media_service import MediaService

# Cabeceras mínimas de cada formato (basta con los primeros bytes para reconocerlos).
PNG = b"\x89PNG\r\n\x1a\n" + b"\x00" * 32
JPEG = b"\xff\xd8\xff\xe0" + b"\x00" * 32
WEBP = b"RIFF\x00\x00\x00\x00WEBP" + b"\x00" * 32
MP4 = b"\x00\x00\x00\x18ftypmp42" + b"\x00" * 32
MOV = b"\x00\x00\x00\x14ftypqt  " + b"\x00" * 32


class FakeRepo:
    """Sustituto en memoria de `MediaRepo` con el mismo comportamiento observable."""

    def __init__(self):
        self.docs: dict[str, dict] = {}

    async def insert(self, doc):
        _id = str(ObjectId())
        self.docs[_id] = dict(doc)
        return _id

    async def list_all(self, limit=100, skip=0):
        ordered = sorted(self.docs.items(), key=lambda kv: kv[1]["created_at"], reverse=True)
        return [{**d, "id": i} for i, d in ordered][skip : skip + limit]

    async def find(self, _id):
        doc = self.docs.get(_id)
        return {**doc, "id": _id} if doc else None

    async def delete(self, _id):
        return self.docs.pop(_id, None) is not None


@pytest.fixture
def media_dir(tmp_path):
    return tmp_path / "media"


@pytest.fixture
def repo():
    return FakeRepo()


@pytest.fixture
def client(repo, media_dir):
    service = MediaService(repo=repo, media_dir=str(media_dir), max_size=1024)
    app.dependency_overrides[get_media_service] = lambda: service
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()
