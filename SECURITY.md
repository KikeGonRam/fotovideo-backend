# Politica de seguridad

## Reportar una vulnerabilidad

Abre un aviso privado en la pestana Security del repositorio (Report a vulnerability) o escribe al autor por GitHub. No publiques detalles en issues abiertos.

## Alcance y limitaciones conocidas

- La API no tiene autenticacion: debe publicarse detras de un proxy o red de confianza.
- CORS no esta configurado; solo funciona desde el mismo origen o mediante un proxy.
- Los archivos se validan por su contenido (firma binaria) y por tamano maximo (`MAX_FILE_SIZE`), no por el `Content-Type` ni la extension que declare el cliente.
- Las respuestas incluyen la ruta interna (`path`) del archivo guardado.
- Nunca subas el archivo `.env`; usa `.env.example` como plantilla.
