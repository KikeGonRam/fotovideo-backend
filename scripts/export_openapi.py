"""Exporta el esquema OpenAPI a `docs/referencia/openapi.json`.

Uso, desde la raíz del repo: `python -m scripts.export_openapi`
"""

import json
from pathlib import Path

from app.main import app


def main():
    out = Path("docs") / "referencia" / "openapi.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    schema = app.openapi()
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        json.dump(schema, f, ensure_ascii=False, indent=2)
    print(f"OpenAPI exported to {out}")


if __name__ == "__main__":
    main()
