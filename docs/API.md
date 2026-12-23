# API de FV Media

Ruta base: `/api/v1`. La documentacion interactiva esta en `/docs` (Swagger) y `/redoc` con el servidor en ejecucion.

## GET /health

Devuelve `{"status": "ok"}`.

## POST /media/upload

Sube una imagen o un video.

- Cuerpo: `multipart/form-data` con el campo `file`.
- Formatos: JPEG, PNG, WebP, MP4 y MOV. El tipo se determina por el contenido del archivo; el `Content-Type` y el nombre que envie el cliente se ignoran.
- Tamano maximo: `MAX_FILE_SIZE` bytes (10 MB por defecto).

```bash
curl -F "file=@test_assets/sample.png" http://localhost:8000/api/v1/media/upload
```

Respuesta 200:

```json
{
  "id": "6974660d65ecf5cfbe7083eb",
  "filename": "0b8e5c0a8d9a4f4f9a4f0c6f1c2d3e4f.png",
  "content_type": "image/png",
  "size": 12345,
  "path": "media/images/0b8e5c0a8d9a4f4f9a4f0c6f1c2d3e4f.png",
  "created_at": "2026-01-24T00:00:00Z"
}
```

Errores: `413` (demasiado grande), `415` (formato no permitido), `422` (falta `file`).

## GET /media

Lista los archivos del mas reciente al mas antiguo.

- `limit`: de 1 a 500 (por defecto 100).
- `skip`: desplazamiento, 0 o mayor.

```bash
curl "http://localhost:8000/api/v1/media?limit=20&skip=0"
```

## DELETE /media/{id}

Borra el archivo del disco y su registro. Responde `{"deleted": "<id>"}`, o `404` si el id no existe o no tiene formato valido. Solo se borran archivos dentro de `MEDIA_DIR`.

## Notas

- El campo `path` expone la ruta interna del archivo; no hay endpoint de descarga, asi que sirve la carpeta de medios con tu propio proxy si necesitas mostrarlos.
- No hay autenticacion ni CORS (ver `SECURITY.md`).
