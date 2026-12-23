"""Exporta el esquema OpenAPI de la aplicación a `docs/openapi.json`.

Ejecutar desde la raíz del proyecto (donde está la carpeta `backend`):

```powershell
cd backend
python export_openapi.py
```
"""

import json
from pathlib import Path

from app.main import app


def main():
    out = Path("docs") / "openapi.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    schema = app.openapi()
    with open(out, "w", encoding="utf-8") as f:
        json.dump(schema, f, ensure_ascii=False, indent=2)
    print(f"OpenAPI exported to {out}")


if __name__ == "__main__":
    main()
