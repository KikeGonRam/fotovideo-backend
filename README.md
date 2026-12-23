# fotovideo-backend

[![CI](https://github.com/KikeGonRam/fotovideo-backend/actions/workflows/ci.yml/badge.svg)](https://github.com/KikeGonRam/fotovideo-backend/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.12-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB-47A248?logo=mongodb&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)

API REST para subir, listar y borrar fotos y videos. Está hecha con FastAPI y guarda los metadatos en MongoDB (driver asíncrono Motor); los archivos se guardan en disco.

![Documentación interactiva de la API (Swagger)](docs/capturas/swagger.png)

## Qué hace

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/v1/health` | Estado del servicio |
| POST | `/api/v1/media/upload` | Sube un archivo (`multipart/form-data`, campo `file`) |
| GET | `/api/v1/media?limit=100&skip=0` | Lista los archivos, del más nuevo al más antiguo, con paginación |
| DELETE | `/api/v1/media/{id}` | Borra el archivo y su registro |

Formatos aceptados: JPEG, PNG y WebP (imágenes), MP4 y MOV (videos).

### Cómo se valida una subida

El servidor no confía en lo que declara el cliente:

- El tipo real se detecta por la firma binaria del contenido (no por el `Content-Type` ni por la extensión del nombre).
- La extensión con la que se guarda se deriva del tipo detectado y el nombre en disco es un UUID, así que un nombre malicioso nunca llega al sistema de archivos.
- El tamaño se comprueba mientras se lee: se leen como máximo `MAX_FILE_SIZE + 1` bytes y, si se pasa, se responde 413 sin guardar nada.

| Código | Cuándo |
|---|---|
| 200 | Archivo guardado |
| 413 | Supera `MAX_FILE_SIZE` |
| 415 | El contenido no es un formato permitido |
| 422 | Falta el campo `file` o los parámetros de paginación son inválidos |
| 404 | Al borrar: el id no existe o no es un identificador válido |

Ejemplo:

```bash
curl -F "file=@test_assets/sample.png" http://localhost:8000/api/v1/media/upload
```

## Arranque rápido

### Con Docker (recomendado)

```bash
docker compose up --build
```

Levanta MongoDB 7 y la API en `http://localhost:8000` (puertos publicados solo en `127.0.0.1`). La documentación interactiva queda en `/docs` y `/redoc`. Los archivos subidos persisten en el volumen `media-data`.

### Sin Docker

Requiere Python 3.12 y un MongoDB accesible.

```bash
python -m venv .venv
source .venv/bin/activate        # En Windows: .venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
cp .env.example .env             # Ajusta MONGO_URI si hace falta
uvicorn app.main:app --reload
```

También hay un `environment.yml` para Conda.

## Configuración

Variables de entorno (ver `.env.example`):

| Variable | Valor por defecto | Descripción |
|---|---|---|
| `MONGO_URI` | `mongodb://localhost:27017` | Conexión a MongoDB |
| `DATABASE_NAME` | `fv_media` | Base de datos |
| `MEDIA_DIR` | `media` | Carpeta donde se guardan los archivos |
| `MAX_FILE_SIZE` | `10485760` | Tamaño máximo por archivo, en bytes (10 MB) |

## Estructura

```
app/
  api/v1/routes/     Rutas HTTP (health, media)
  core/              Configuracion y errores de dominio
  db/                Conexion a MongoDB y repositorio
  models/ schemas/   Modelo de documento y esquemas de respuesta
  services/          Logica: validar, guardar y borrar
  utils/             Deteccion de tipo por contenido y manejo de archivos
  tests/             Pruebas
scripts/             Utilidades (fixtures, prueba de carga, reporte)
docs/                API, pruebas, CI y OpenAPI exportado
```

Las rutas solo traducen HTTP; la lógica vive en `MediaService`, que recibe su repositorio y sus límites por parámetro, por eso las pruebas lo ejercitan sin base de datos real.

## Pruebas y calidad

```bash
pytest --cov           # pruebas con cobertura
ruff check . && ruff format --check .
```

- La mayoría de las pruebas usan un repositorio falso en memoria y una carpeta temporal: validan formatos, firma binaria, límites de tamaño, paginación y que nunca se borre un archivo fuera de la carpeta de medios.
- `test_repo_mongo.py` prueba el repositorio contra un MongoDB real en una base temporal; se omite solo si no hay MongoDB disponible. En CI siempre corre.
- La CI exige 90 % de cobertura mínima, además de la colección de Postman con Newman, el análisis de dependencias con `pip-audit` y la construcción de la imagen Docker (ver `docs/CI.md`).

## Seguridad

Lee `SECURITY.md`: la API no incluye autenticación ni CORS, así que debe publicarse detrás de un proxy o en una red de confianza. Dependabot revisa dependencias de pip, Docker, Actions y npm cada semana.

## Documentación adicional

- [API](docs/API.md)
- [Pruebas](docs/Testing.md)
- [Postman y Newman](docs/Postman.md)
- [CI](docs/CI.md)
- [OpenAPI exportado](docs/openapi.json) (se regenera con `python export_openapi.py`)

## Licencia

Ver [LICENSE](LICENSE).
