# Postman y Newman

Archivos: `postman_collection.json` y `postman_env.json` (variable `base_url`).

La coleccion hace tres cosas en orden: sube `test_assets/sample.png`, guarda el `id` devuelto, lista los medios y borra el que se subio.

Con la API en marcha y MongoDB disponible:

```bash
npx newman run postman_collection.json -e postman_env.json --working-dir .
```

`--working-dir .` es necesario para que Newman encuentre `test_assets/sample.png`.

Para un reporte HTML, instala `newman-reporter-htmlextra` (ver `backend/package.json`) y agrega `-r htmlextra`.
