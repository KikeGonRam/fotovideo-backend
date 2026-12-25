"""Cabeceras mínimas de cada formato: bastan los primeros bytes para reconocerlos."""

PNG = b"\x89PNG\r\n\x1a\n" + b"\x00" * 32
JPEG = b"\xff\xd8\xff\xe0" + b"\x00" * 32
WEBP = b"RIFF\x00\x00\x00\x00WEBP" + b"\x00" * 32
MP4 = b"\x00\x00\x00\x18ftypmp42" + b"\x00" * 32
MOV = b"\x00\x00\x00\x14ftypqt  " + b"\x00" * 32


def subir(cliente, contenido: bytes, name="archivo.bin", declared="application/octet-stream"):
    return cliente.post("/api/v1/media/upload", files={"file": (name, contenido, declared)})
