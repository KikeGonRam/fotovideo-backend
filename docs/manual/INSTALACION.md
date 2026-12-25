# Instalación

## Con Docker

```bash
docker compose up --build
```

Levanta la API en <http://localhost:8000> con su MongoDB. Los dos puertos solo se abren en tu equipo (`127.0.0.1`). Los archivos subidos se conservan en el volumen `media-data`.

## Sin Docker

Necesitas Python 3.12 y un MongoDB en marcha.

```bash
python -m venv .venv
source .venv/bin/activate        # En Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

Con Conda, `conda env create -f environment.yml` prepara el mismo entorno con las herramientas de desarrollo.

## Variables

| Variable | Para qué sirve | Por defecto |
| --- | --- | --- |
| `MONGO_URI` | Conexión a MongoDB | `mongodb://localhost:27017` |
| `DATABASE_NAME` | Base de datos | `fv_media` |
| `MEDIA_DIR` | Carpeta de los archivos | `media` |
| `MAX_FILE_SIZE` | Tamaño máximo de cada archivo, en bytes | `10485760` (10 MB) |

## Utilidades

Se ejecutan desde la raíz del repo.

| Comando | Qué hace |
| --- | --- |
| `python -m scripts.export_openapi` | Actualiza `docs/referencia/openapi.json` |
| `python -m scripts.load_fixtures` | Añade dos registros de ejemplo |
| `python -m scripts.teardown_fixtures` | Quita los registros de ejemplo |
| `python -m scripts.fix_media_classification` | Pasa a `images/` las fotos que estén en `videos/` |
| `python -m scripts.stress_upload --count 100` | Mide muchas subidas seguidas; deja los archivos guardados |
| `python -m scripts.generate_collection_report` | Repite la colección de Postman y escribe un informe HTML |

## Problemas comunes

| Síntoma | Causa y solución |
| --- | --- |
| Las rutas de archivos tardan y responden 500 | MongoDB no está disponible: revisa `MONGO_URI`. `/api/v1/health` no lo comprueba |
| Una subida responde 413 | El archivo pasa de `MAX_FILE_SIZE` |
| Una subida responde 415 | El contenido no es de un formato aceptado, aunque el nombre lo parezca |
