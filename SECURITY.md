# Seguridad

## Comunicar un fallo

Escribe en privado a [KikeGonRam](https://github.com/KikeGonRam) con los pasos para reproducirlo. No abras una incidencia con los detalles ni incluyas contraseñas o datos reales. Solo se corrige la versión de `main`.

## Medidas aplicadas

- El tipo se decide por el contenido del archivo, no por lo que declare el cliente.
- El nombre en disco es aleatorio y su extensión depende del tipo reconocido.
- El tamaño máximo se comprueba antes de guardar.
- El borrado se limita a la carpeta de medios; una prueba lo comprueba.
- El contenedor usa un usuario sin privilegios y Compose solo abre los puertos en el propio equipo.

## Riesgos conocidos

- **No hay inicio de sesión.** Cualquiera que llegue a la API puede subir y borrar archivos. Publícala solo detrás de un proxy que controle el acceso o en una red de confianza.
- No hay límite de peticiones: se puede llenar el disco.
- Las respuestas incluyen la ruta interna del archivo.
- CORS no está configurado, así que un navegador solo puede leer las respuestas desde el mismo dominio.
