# Pruebas

## Niveles

| Nivel | Pruebas | Comando | Necesita |
| --- | --- | --- | --- |
| UT · `tests/UT` | 16 | `pytest tests/UT` | nada |
| SIT · `tests/SIT` | 28 | `pytest tests/SIT` | nada; dos de ellas, MongoDB |
| UAT · `tests/UAT` | 2 recorridos | `pytest tests/UAT` | nada |

Las dos pruebas de las consultas reales usan una base con nombre único y la borran al terminar. Se omiten si no hay un MongoDB en `MONGO_URI`:

```bash
pip install -r requirements-dev.txt
docker compose up -d mongo
pytest --cov
```

## Qué cubre cada archivo

| Funcionalidad | Nivel | Archivo |
| --- | --- | --- |
| Tipos aceptados, tamaño, guardar y borrar | UT | `test_archivos.py` |
| Subida de cada formato y rechazo de los demás (413, 415, 422) | SIT | `test_media_api.py` |
| Lista por páginas y sus límites | SIT | `test_media_api.py` |
| Borrado, 404 e intento de borrar fuera de la carpeta | SIT | `test_media_api.py` |
| Estado de la API | SIT | `test_health.py` |
| Consultas reales, orden e identificadores mal escritos | SIT | `test_repositorio_mongo.py` |
| Subir, equivocarse de archivo, revisar y borrar dos veces | UAT | `test_recorrido.py` |
| Subir dos veces el mismo archivo | UAT | `test_recorrido.py` |

## Colección de Postman

`tests/postman/coleccion.json` sube `test_assets/sample.png`, lista los archivos y borra el que subió. Con la API en marcha, desde la raíz del repo:

```bash
npx newman@6 run tests/postman/coleccion.json -e tests/postman/entorno.json --working-dir .
```

`tests/postman/informes/` conserva dos informes de ejecuciones antiguas.

## Evidencia

Última ejecución, 24 de diciembre de 2026, con MongoDB 7:

```text
$ pytest --cov --cov-fail-under=90
..............................................                           [100%]
TOTAL                                 182      1    99%
Required test coverage of 90% reached. Total coverage: 99.45%
46 passed, 1 warning in 1.22s
```

El aviso es de FastAPI sobre una versión futura de `httpx`. El [CI](https://github.com/KikeGonRam/fotovideo-backend/actions/workflows/ci.yml) repite estas pruebas con MongoDB y además:

| Trabajo | Qué hace |
| --- | --- |
| `test` | Ruff, pruebas con un mínimo del 90 % de cobertura y `pip-audit` |
| `api-contract` | Arranca la API y ejecuta la colección con Newman |
| `docker` | Construye la imagen, levanta Compose y consulta `/api/v1/health` |

## Qué no se comprueba

- Archivos reales de cada formato: las pruebas usan sus primeros bytes. Solo Newman sube un PNG completo.
- Varias subidas a la vez y una caída de MongoDB a mitad de una subida.
- Los comandos de `scripts/`, salvo `export_openapi`, que se ejecutó a mano.
