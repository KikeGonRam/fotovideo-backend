from pathlib import Path

import pytest

from app.tests.conftest import JPEG, MOV, MP4, PNG, WEBP


def upload(client, content: bytes, name="archivo.bin", declared="application/octet-stream"):
    return client.post("/api/v1/media/upload", files={"file": (name, content, declared)})


@pytest.mark.parametrize(
    ("content", "mime", "ext", "folder"),
    [
        (PNG, "image/png", ".png", "images"),
        (JPEG, "image/jpeg", ".jpg", "images"),
        (WEBP, "image/webp", ".webp", "images"),
        (MP4, "video/mp4", ".mp4", "videos"),
        (MOV, "video/quicktime", ".mov", "videos"),
    ],
)
def test_upload_accepts_each_format(client, media_dir, content, mime, ext, folder):
    r = upload(client, content)
    assert r.status_code == 200
    body = r.json()
    assert body["content_type"] == mime
    assert body["size"] == len(content)
    saved = Path(body["path"])
    assert saved.parent == media_dir / folder
    assert saved.suffix == ext
    assert saved.read_bytes() == content


def test_type_comes_from_the_bytes_not_from_the_client(client):
    # El cliente dice que es un video, pero los bytes son un PNG.
    r = upload(client, PNG, name="video.mp4", declared="video/mp4")
    assert r.json()["content_type"] == "image/png"


def test_extension_is_never_taken_from_the_filename(client):
    r = upload(client, PNG, name="../../evil.php")
    assert r.status_code == 200
    assert r.json()["path"].endswith(".png")
    assert "evil" not in r.json()["filename"]


@pytest.mark.parametrize(
    "content",
    [b"<script>alert(1)</script>", b"MZ\x90\x00 ejecutable", b"", b"GIF89a....."],
)
def test_upload_rejects_unsupported_content_even_if_declared_as_image(client, media_dir, content):
    r = upload(client, content, name="foto.png", declared="image/png")
    assert r.status_code == 415
    assert not media_dir.exists()


def test_upload_rejects_files_over_the_limit(client, media_dir):
    r = upload(client, PNG + b"\x00" * 1024)
    assert r.status_code == 413
    assert not media_dir.exists()


def test_upload_accepts_a_file_exactly_at_the_limit(client):
    assert upload(client, PNG + b"\x00" * (1024 - len(PNG))).status_code == 200


def test_upload_requires_a_file(client):
    assert client.post("/api/v1/media/upload").status_code == 422


def test_list_returns_newest_first_and_paginates(client):
    ids = [upload(client, PNG).json()["id"] for _ in range(3)]
    listed = client.get("/api/v1/media").json()
    assert [m["id"] for m in listed] == ids[::-1]
    page = client.get("/api/v1/media", params={"limit": 1, "skip": 1}).json()
    assert [m["id"] for m in page] == [ids[1]]


@pytest.mark.parametrize("params", [{"limit": 0}, {"limit": 501}, {"skip": -1}])
def test_list_validates_pagination(client, params):
    assert client.get("/api/v1/media", params=params).status_code == 422


def test_delete_removes_record_and_file(client):
    body = upload(client, PNG).json()
    r = client.delete(f"/api/v1/media/{body['id']}")
    assert r.status_code == 200
    assert r.json() == {"deleted": body["id"]}
    assert not Path(body["path"]).exists()
    assert client.get("/api/v1/media").json() == []


@pytest.mark.parametrize("item_id", ["no-es-un-objectid", "0" * 24, "../../etc/passwd"])
def test_delete_unknown_or_malformed_id_is_404(client, item_id):
    # Antes un id mal formado provocaba un error 500.
    assert client.delete(f"/api/v1/media/{item_id}").status_code == 404


def test_delete_never_removes_files_outside_the_media_folder(client, repo, tmp_path):
    outside = tmp_path / "importante.txt"
    outside.write_text("no borrar")
    body = upload(client, PNG).json()
    # Registro alterado en la base de datos: apunta fuera de la carpeta de medios.
    repo.docs[body["id"]]["path"] = str(outside)

    assert client.delete(f"/api/v1/media/{body['id']}").status_code == 200
    assert outside.read_text() == "no borrar"


def test_unexpected_value_error_becomes_400(client):
    from app.api.v1.routes.media import get_media_service
    from app.main import app

    class Broken:
        async def upload_media(self, _file):
            raise ValueError("dato inválido")

    app.dependency_overrides[get_media_service] = lambda: Broken()
    r = upload(client, PNG)
    assert r.status_code == 400
    assert r.json()["detail"] == "dato inválido"


def test_default_service_is_created_lazily_without_connecting():
    from app.api.v1.routes.media import get_media_service
    from app.services.media_service import MediaService

    assert isinstance(get_media_service(), MediaService)
