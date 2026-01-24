# API - FV Media

Base path: `/api/v1`

Endpoints principales:

- POST `/media/upload` — Subir imagen o video.
  - Request: `multipart/form-data` con campo `file` (archivo).
  - Response 200: JSON con `id`, `filename`, `content_type`, `size`, `path`, `created_at`.

Ejemplos:

Request (curl):

```bash
curl -X POST "http://localhost:8000/api/v1/media/upload" \
  -F "file=@test_assets/sample.jpg"
```

Response 200 (ejemplo):

```json
{
  "id": "6974660d65ecf5cfbe7083eb",
  "filename": "6974660d65ecf5cfbe7083eb.jpg",
  "content_type": "image/jpeg",
  "size": 12345,
  "path": "media/images/6974660d65ecf5cfbe7083eb.jpg",
  "created_at": "2026-01-24T00:00:00Z"
}
```

- GET `/media` — Listar todos los medios.
  - Response 200: Array de objetos media.

Response 200 (ejemplo):

```json
[
  {
    "id": "6974660d65ecf5cfbe7083eb",
    "filename": "6974660d65ecf5cfbe7083eb.jpg",
    "content_type": "image/jpeg",
    "size": 12345,
    "path": "media/images/6974660d65ecf5cfbe7083eb.jpg",
    "created_at": "2026-01-24T00:00:00Z"
  }
]
```

- DELETE `/media/{id}` — Eliminar archivo por ID.
  - Response 200: `{ "deleted": "<id>" }` o 404 si no existe.

Response 200 (ejemplo):

```json
{
  "deleted": "6974660d65ecf5cfbe7083eb"
}
```

Documentación interactiva (Swagger/OpenAPI):

- FastAPI sirve la UI en `/docs` y `/redoc` cuando el servidor está en ejecución.
- Para exportar el OpenAPI JSON localmente, ejecutar `python export_openapi.py` desde la carpeta `backend`.
