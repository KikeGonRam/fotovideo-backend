# CI (GitHub Actions)

Descripción breve del workflow: `.github/workflows/ci.yml` realiza los siguientes pasos:

- Checkout del repo.
- Setup Python 3.11 e instalación de dependencias desde `backend/requirements.txt`.
- Arranca Uvicorn y un servicio de MongoDB (imagen `mongo:5.0`).
- Ejecuta `pytest`.
- Instala `newman` y ejecuta la colección Postman para pruebas de integración.

Variables y secretos:

- En local, use `.env` o `MONGO_URI` en `backend/.env`.
- En CI, para usar un MongoDB externo (Atlas) agregue el secreto `MONGO_URI` y modifique el workflow para usar `secrets.MONGO_URI`.

Notas:

- Si necesita datos iniciales, cree un pequeño script Python que cargue fixtures y añádalo al workflow antes de ejecutar pruebas.
