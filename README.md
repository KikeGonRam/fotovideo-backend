# fotovideo-backend · API de fotos y videos

Backend para subir, listar y borrar fotos y videos. Guarda los archivos en disco y sus datos en MongoDB.

[![CI](https://github.com/KikeGonRam/fotovideo-backend/actions/workflows/ci.yml/badge.svg)](https://github.com/KikeGonRam/fotovideo-backend/actions/workflows/ci.yml)

[Documentación](docs/README.md) · [Arquitectura](docs/referencia/ARQUITECTURA.md) · [Rutas](docs/referencia/API.md) · [Contribuir](CONTRIBUTING.md) · [Seguridad](SECURITY.md)

![Documentación interactiva de la API](docs/assets/capturas/api/01-documentacion.png)

## Funcionalidades

- Acepta fotos JPEG, PNG y WebP, y videos MP4 y MOV.
- Reconoce el tipo por el contenido, no por el nombre ni por lo que diga el cliente.
- Rechaza los archivos que pasan del tamaño máximo sin guardarlos.
- Lista por páginas, del más reciente al más antiguo.
- Al borrar quita el registro y el archivo, y nunca toca nada fuera de su carpeta.
- Documentación interactiva en `/docs`.

## Arquitectura

```mermaid
flowchart LR
  app([<b>App o sitio web</b>])
  subgraph api [API FastAPI]
    rutas[<b>api/v1/routes</b><br/>HTTP]
    serv[<b>MediaService</b><br/>reglas]
    repo[<b>MediaRepo</b><br/>consultas]
    rutas --> serv --> repo
  end
  disco[(<b>Disco</b><br/>images, videos)]
  db[(<b>MongoDB</b><br/>media)]
  app --> rutas
  serv --> disco
  repo --> db

  classDef grupo fill:none,stroke:#8c959f,stroke-dasharray:4 4
  classDef cliente fill:#0969da,stroke:#0a3069,color:#fff,rx:8,ry:8
  classDef entrada fill:#8250df,stroke:#512a97,color:#fff,rx:8,ry:8
  classDef logica fill:#1a7f37,stroke:#0f5323,color:#fff,rx:8,ry:8
  classDef dato fill:#bc4c00,stroke:#762c00,color:#fff,rx:8,ry:8
  class app cliente
  class rutas entrada
  class serv,repo logica
  class disco,db dato
  class api grupo
```

| Componente | Tecnología |
| --- | --- |
| API | Python 3.12 y FastAPI |
| Datos | MongoDB 7 con Motor, un driver asíncrono |
| Archivos | Disco local o un volumen de Docker |
| Calidad | pytest, Newman, Ruff, pip-audit y GitHub Actions |

## Inicio rápido

Requisitos: Docker con Compose.

```bash
docker compose up --build
```

Abre <http://localhost:8000/docs>. La [guía de instalación](docs/manual/INSTALACION.md) explica cómo hacerlo sin Docker y las variables.

## Pruebas

| Nivel | Comando | Qué comprueba |
| --- | --- | --- |
| UT | `pytest tests/UT` | Reconocer el tipo, guardar y borrar archivos |
| SIT | `pytest tests/SIT` | Rutas y, si hay MongoDB, las consultas reales |
| UAT | `pytest tests/UAT` | Subir, revisar y borrar como lo haría una persona |

## Documentación

| Necesidad | Guía |
| --- | --- |
| Instalar y configurar | [Instalación](docs/manual/INSTALACION.md) |
| Rutas, errores y ejemplos | [API](docs/referencia/API.md) |
| Capas, carpetas y recorrido de una subida | [Arquitectura](docs/referencia/ARQUITECTURA.md) |
| Qué se guarda de cada archivo | [Base de datos](docs/referencia/BASE_DE_DATOS.md) |
| Niveles, matriz, Postman y evidencia | [Pruebas](docs/referencia/PRUEBAS.md) |
| Por qué está hecho así y sus límites | [Decisiones](docs/referencia/DECISIONES.md) |
