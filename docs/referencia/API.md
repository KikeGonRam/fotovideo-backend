# API

Ruta base: `/api/v1`. No hay inicio de sesión. La documentación interactiva está en `/docs` y `/redoc`, y el esquema exportado, en [openapi.json](openapi.json).

| Método | Ruta | Qué hace | Respuesta |
| --- | --- | --- | --- |
| GET | `/health` | Indica que la API está en marcha | 200 |
| POST | `/media/upload` | Sube un archivo en el campo `file` | 200 con sus datos |
| GET | `/media?limit=100&skip=0` | Lista, del más reciente al más antiguo | 200 |
| DELETE | `/media/{id}` | Borra el archivo y su registro | 200 o 404 |

`limit` admite de 1 a 500 y `skip`, desde 0.

## Ejemplo

```bash
curl -F "file=@foto.png" http://localhost:8000/api/v1/media/upload
```

Una subida real desde `/docs`, con su respuesta:

![Subida de una foto y respuesta de la API](../assets/capturas/api/02-subida.png)

`path` es la ruta interna del archivo. La API no tiene una ruta para descargarlo: si tu sitio lo necesita, sirve la carpeta de medios con un proxy.

## Errores

| Código | Cuándo |
| --- | --- |
| 404 | Al borrar, el id no existe o no tiene un formato válido |
| 413 | El archivo pasa de `MAX_FILE_SIZE` |
| 415 | El contenido no es JPEG, PNG, WebP, MP4 ni MOV |
| 422 | Falta `file`, o `limit` o `skip` están fuera de rango |

El motivo viene en `detail`. En los 422 es una lista y `loc` indica el campo, como `["query","limit"]`.
