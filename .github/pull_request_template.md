## Qué cambia y por qué

## Validación

| Comando o comprobación | Resultado |
| --- | --- |
| `ruff check .` | |
| `ruff format --check .` | |
| `pytest --cov` | |

## Revisión

- [ ] No incluye claves ni fotos o videos de personas reales.
- [ ] Si cambia una variable, está en `.env.example` y en la guía de instalación.
- [ ] Si cambia una ruta, está en `docs/referencia/API.md`, en `openapi.json` y tiene una prueba.
- [ ] Si cambia lo que se guarda, está en la guía de la base de datos.
