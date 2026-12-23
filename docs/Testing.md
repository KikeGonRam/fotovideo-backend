# Pruebas

```bash
pip install -r requirements-dev.txt
pytest --cov
ruff check . && ruff format --check .
```

## Pruebas unitarias y de API (pytest)

| Archivo | Que cubre |
|---|---|
| `app/tests/test_media.py` | Endpoint de salud |
| `app/tests/test_media_api.py` | Subida, listado y borrado por HTTP: formatos, tipo por firma binaria, 413/415/422, paginacion, ids malformados, que no se borre fuera de la carpeta de medios |
| `app/tests/test_units.py` | Validadores y manejo de archivos |
| `app/tests/test_repo_mongo.py` | Repositorio contra MongoDB real (base temporal); se omite si no hay MongoDB |

`conftest.py` define un repositorio falso en memoria y una carpeta temporal, por lo que casi todo corre sin servicios externos.

Para ejecutar tambien las pruebas con MongoDB, levanta uno (por ejemplo `docker compose up -d mongo`) y exporta `MONGO_URI`.

## Pruebas de contrato (Postman + Newman)

Ver [Postman.md](Postman.md). Se ejecutan en CI contra la API real.
