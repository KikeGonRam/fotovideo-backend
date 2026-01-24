# Postman / Newman

Importar colección: `backend/postman_collection.json`.
Importar entorno: `backend/postman_env.json`.

Ejecución local (requiere Node.js y newman):

```powershell
npm install -g newman
cd backend
newman run postman_collection.json -e postman_env.json
```

Notas:
- La colección contiene tests que validan status codes y estructura de respuestas.
- El request `Upload Media` usa `test_assets/sample.jpg` como archivo de ejemplo.
- En CI se usa `newman run backend/postman_collection.json --env-var "base_url=http://localhost:8000"`.
