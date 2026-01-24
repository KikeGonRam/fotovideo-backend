# Testing

Unitarias / Caja blanca: `pytest`

```powershell
conda activate FV
cd backend
pytest -q
```

Estructura de pruebas:

- `app/tests/test_media.py` — pruebas del endpoint de `health` (TestClient).
- `app/tests/test_files.py` — verifica existencia de directorios `media`.

Pruebas de caja negra / integración: usar Postman + Newman (ver `Postman.md`).

En CI se ejecutan ambos: primero `pytest`, luego `newman`.
