# Integracion continua

El workflow `.github/workflows/ci.yml` corre en cada push a `main` y en cada pull request, con permisos de solo lectura.

| Job | Que hace |
|---|---|
| `test` | Instala dependencias, ejecuta `ruff check` y `ruff format --check`, corre `pytest` con cobertura minima de 90 % contra un servicio `mongo:7` (incluye las pruebas del repositorio) y audita las dependencias con `pip-audit` |
| `api-contract` | Arranca la API con Uvicorn y MongoDB y ejecuta la coleccion de Postman con Newman |
| `docker` | Construye la imagen y levanta `docker compose` esperando que los servicios esten sanos, luego prueba `/api/v1/health` |

Dependabot propone actualizaciones semanales de pip, Docker, GitHub Actions y npm.

Para usar un MongoDB externo en CI guarda `MONGO_URI` como secreto del repositorio y referencialo con `secrets.MONGO_URI` en el workflow.
