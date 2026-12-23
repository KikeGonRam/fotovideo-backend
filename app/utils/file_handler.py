"""Lectura y escritura de archivos en la carpeta de medios."""

import os
from pathlib import Path
from uuid import uuid4

from app.core.settings import MEDIA_DIR
from app.utils.validators import EXTENSIONS


def save_file_bytes(content: bytes, content_type: str, media_dir: str = MEDIA_DIR) -> str:
    """Guarda los bytes en `images/` o `videos/` con un nombre aleatorio.

    La extensión sale del tipo ya validado, nunca del nombre que mandó el cliente.
    Devuelve la ruta del archivo creado.
    """
    sub = "images" if content_type.startswith("image") else "videos"
    dest_dir = Path(media_dir) / sub
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest_path = dest_dir / f"{uuid4().hex}{EXTENSIONS[content_type]}"
    dest_path.write_bytes(content)
    return str(dest_path)


def delete_file(path: str | None, media_dir: str = MEDIA_DIR) -> bool:
    """Borra un archivo, pero solo si está dentro de la carpeta de medios.

    Evita que un registro alterado en la base de datos haga borrar archivos
    ajenos. Devuelve `True` si se borró algo.
    """
    if not path:
        return False
    root = Path(media_dir).resolve()
    target = Path(path).resolve()
    if root not in target.parents:
        return False
    try:
        os.remove(target)
    except FileNotFoundError:
        return False
    return True
