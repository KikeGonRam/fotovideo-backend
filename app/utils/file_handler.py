import os
from uuid import uuid4
from pathlib import Path
from app.core.settings import MEDIA_DIR


def save_file_bytes(content: bytes, filename: str, content_type: str) -> str:
    root = Path(MEDIA_DIR)
    root.mkdir(parents=True, exist_ok=True)
    ct = content_type or ""
    sub = "images" if ct.startswith("image") else "videos"
    dest_dir = root / sub
    dest_dir.mkdir(parents=True, exist_ok=True)
    ext = Path(filename).suffix
    out_name = f"{uuid4().hex}{ext}"
    dest_path = dest_dir / out_name
    with open(dest_path, "wb") as f:
        f.write(content)
    return str(dest_path)


async def save_file(upload_file) -> str:
    content = await upload_file.read()
    return save_file_bytes(
        content,
        upload_file.filename,
        upload_file.content_type or "",
    )


def delete_file(path: str) -> None:
    try:
        os.remove(path)
    except Exception:
        pass
