# Base de datos

Una colección de MongoDB, `media`, con un documento por archivo. El archivo no se guarda en la base, solo en el disco.

```mermaid
erDiagram
  media {
    ObjectId _id PK "la API lo devuelve como id"
    string filename "nombre aleatorio con su extensión"
    string content_type "tipo reconocido por el contenido"
    int size "en bytes"
    string path "ruta en el disco"
    date created_at "en UTC"
  }
```

- El nombre original del archivo no se guarda.
- Subir dos veces el mismo archivo crea dos registros y dos copias.
- Los registros de ejemplo de `scripts/load_fixtures.py` llevan además `fixture: true` y no tienen archivo.
- No hay índices aparte del de `_id`; con muchos registros convendría uno en `created_at`.
