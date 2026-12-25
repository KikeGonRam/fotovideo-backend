# Arquitectura

API de FastAPI sin interfaz propia: la usa una aplicación o un sitio web aparte.

## Capas

```mermaid
flowchart TB
  app([<b>App o sitio web</b>])
  subgraph gEntrada [Entrada HTTP]
    direction LR
    main[<b>main.py</b><br/>create_app]
    rutas[<b>api/v1/routes</b><br/>health, media]
    esq[<b>schemas</b><br/>MediaOut]
    main --> rutas --> esq
  end
  subgraph gReglas [Reglas]
    direction LR
    serv[<b>services</b><br/>MediaService]
    val[<b>utils/validators</b><br/>tipo real]
    arch[<b>utils/file_handler</b><br/>guardar y borrar]
    serv --> val
    serv --> arch
  end
  repo[<b>db/repositories</b><br/>MediaRepo]
  disco[(<b>Disco</b><br/>images, videos)]
  db[(<b>MongoDB</b><br/>media)]
  app --> main
  rutas -->|Depends| serv
  serv --> repo --> db
  arch --> disco

  classDef grupo fill:none,stroke:#8c959f,stroke-dasharray:4 4
  classDef cliente fill:#0969da,stroke:#0a3069,color:#fff,rx:8,ry:8
  classDef entrada fill:#8250df,stroke:#512a97,color:#fff,rx:8,ry:8
  classDef logica fill:#1a7f37,stroke:#0f5323,color:#fff,rx:8,ry:8
  classDef dato fill:#bc4c00,stroke:#762c00,color:#fff,rx:8,ry:8
  class app cliente
  class main,rutas,esq entrada
  class serv,val,arch,repo logica
  class disco,db dato
  class gEntrada,gReglas grupo
```

| Carpeta | Responsabilidad |
| --- | --- |
| `app/api/v1/routes/` | Rutas. Convierten los errores del servicio en códigos HTTP |
| `app/services/` | Reglas de subida, listado y borrado |
| `app/utils/` | Reconocer el tipo por los primeros bytes; guardar y borrar archivos |
| `app/db/` | Conexión a MongoDB y consultas |
| `app/models/`, `app/schemas/` | Documento que se guarda y datos que se devuelven |
| `app/core/` | Variables de entorno y errores propios |
| `scripts/` | Utilidades que se ejecutan a mano |
| `tests/` | Pruebas por niveles y colección de Postman |

## Recorrido de una subida

```mermaid
sequenceDiagram
  autonumber
  actor P as App
  box rgba(130, 80, 223, 0.25) Entrada HTTP
    participant R as routes/media
  end
  box rgba(26, 127, 55, 0.25) Reglas
    participant S as MediaService
    participant V as validators
  end
  box rgba(188, 76, 0, 0.25) Datos
    participant D as Disco
    participant M as MongoDB
  end
  P->>R: POST /media/upload
  R->>S: upload_media(file)
  S->>S: lee como máximo MAX_FILE_SIZE + 1 bytes
  alt pasa del máximo
    S-->>R: FileTooLarge
    R-->>P: 413
  else tamaño correcto
    S->>V: detect_content_type(primeros bytes)
    alt formato no aceptado
      S-->>R: UnsupportedMediaType
      R-->>P: 415
    else formato aceptado
      S->>D: guarda con un nombre aleatorio
      S->>M: inserta sus datos
      R-->>P: 200 con el id
    end
  end
```
