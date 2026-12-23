"""Errores de dominio de la subida de archivos.

Heredan de `ValueError` para que el código antiguo que capturaba `ValueError`
siga funcionando; las rutas los traducen a códigos HTTP concretos.
"""


class UnsupportedMediaType(ValueError):
    """El archivo no es una imagen o video permitido (HTTP 415)."""


class FileTooLarge(ValueError):
    """El archivo supera `MAX_FILE_SIZE` (HTTP 413)."""
