# Backend FV

[![CI](https://github.com/KikeGonRam/fotovideo-backend/actions/workflows/ci.yml/badge.svg)](https://github.com/KikeGonRam/fotovideo-backend/actions/workflows/ci.yml)

[![Docs](https://github.com/KikeGonRam/fotovideo-backend/actions/workflows/deploy-docs.yml/badge.svg)](https://KikeGonRam.github.io/fotovideo-backend/)
[![GHCR](https://img.shields.io/badge/ghcr-ghcr.io%2FKikeGonRam%2Ffotovideo--backend-blue)](https://ghcr.io/packages)


Instrucciones rápidas:

- Crear entorno Conda desde `environment.yml`:

```powershell
conda env create -f backend/environment.yml
conda activate FV
```

- Ejecutar la app:

```powershell
cd backend
uvicorn app.main:app --reload --port 8000
```

La API base está en `/api/v1`.

Postman:

- La colección de Postman está en `backend/postman_collection.json`. Importarla en Postman y ejecutar los casos descritos.

Tests:

- Para ejecutar las pruebas unitarias (Pytest):

```powershell
cd backend
pytest -q
```

Variables de entorno:

- Copiar `.env.example` a `.env` y ajustar `MONGO_URI` si usas MongoDB remoto.
 - Copiar `.env.example` a `.env` y ajustar `MONGO_URI` si usas MongoDB remoto.

Postman / Newman (ejecución local):

- Importa `backend/postman_collection.json` en Postman y `backend/postman_env.json` como entorno.
- Para ejecutar la colección localmente con Newman (requiere Node.js + npm):

```powershell
# instalar newman (solo una vez)
npm install -g newman

# ejecutar la colección usando la variable base_url del entorno
newman run backend/postman_collection.json -e postman_env.json
```

CI (GitHub Actions):

- El workflow `.github/workflows/ci.yml` instala dependencias Python, arranca Uvicorn, ejecuta `pytest` y luego corre la colección Postman con `newman`.
- El workflow también arranca un servicio `mongo:5.0` y exporta `MONGO_URI=mongodb://localhost:27017` y `DATABASE_NAME=fv_media` para que las pruebas y la app usen la base de datos en CI.

Documentación generada:

- Ver la documentación en `backend/docs/`.
- El OpenAPI JSON se puede exportar con `python export_openapi.py` y quedará en `backend/docs/openapi.json`.

Notas sobre MongoDB en CI:

- Si necesitas datos iniciales, añade un paso en el workflow para cargar fixtures (ejecutando un script Python que inserte documentos).
- Para usar MongoDB remoto (Atlas) en CI, guarda `MONGO_URI` como secreto (`MONGO_URI`) y referencia `secrets.MONGO_URI` en el workflow.

Docker (recomendado para entornos locales y despliegue):

Construir y correr con Docker Compose desde la raíz del repo:

```powershell
# construir y arrancar mongo + backend
docker compose up --build -d

# detener
docker compose down
```

Notas:
- El servicio `backend` expone el puerto `8000` y monta `backend/media` en el contenedor en `/data/media`.
- La variable `MONGO_URI` dentro del contenedor apunta a `mongodb://mongo:27017`.

Newman report (CI):

- GitHub Actions genera el reporte HTML de Newman (`backend/reports/newman-report.html`) y lo sube como artefacto en cada ejecución del workflow `CI`.
- Para descargar el reporte: en GitHub, visita `Actions` → selecciona la ejecución → `Artifacts` → `newman-report`.

Docker image (publicación automática):

- Se añadió un workflow `Publish Docker image` que construye la imagen desde `backend/` y la publica en GitHub Container Registry `ghcr.io/<owner>/fotovideo-backend:latest` cuando haces push a `main`.
- Para usar la imagen publicada (reemplaza `<owner>` por el propietario del repo):

```powershell
docker pull ghcr.io/<owner>/fotovideo-backend:latest
docker run -p 8000:8000 --env MONGO_URI="mongodb://mongo:27017" ghcr.io/<owner>/fotovideo-backend:latest
```

Nota: la publicación requiere que el repositorio tenga permisos de `packages` habilitados; el workflow usa `GITHUB_TOKEN` para autenticarse automáticamente.

Pre-commit / Linters:

- Instalar `pre-commit` y hooks:

```powershell
pip install pre-commit
pre-commit install
pre-commit run --all-files
```

- Reglas incluidas: `ruff`, `black`, `trailing-whitespace`, `end-of-file-fixer`, `check-yaml`.

Makefile:

- Desde la raíz del repo puedes usar el `Makefile` para tareas comunes:

```powershell
make run        # inicia la app con uvicorn (local)
make test       # ejecuta pytest
make newman     # ejecuta la colección Postman con newman
make export-openapi
make load-fixtures
make teardown
make build-docker
make up         # docker compose up
make down       # docker compose down
```



