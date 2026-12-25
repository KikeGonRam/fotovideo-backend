# Decisiones y límites

## Decisiones

| Decisión | Motivo |
| --- | --- |
| El tipo se reconoce por los primeros bytes | El cliente puede mentir en el nombre y en `Content-Type` |
| Nombre aleatorio y extensión según el tipo | Un nombre malicioso nunca llega al disco |
| Se lee un byte más del máximo | Basta para saber que el archivo se pasa, sin leerlo entero |
| Solo se borra dentro de `MEDIA_DIR` | Un registro alterado no puede borrar otros archivos |
| Repositorio y límites se pasan a `MediaService` | Las pruebas usan uno en memoria y una carpeta temporal |
| Los errores propios heredan de `ValueError` | El código que ya capturaba `ValueError` sigue funcionando |

## Límites conocidos

- No hay inicio de sesión: cualquiera que llegue a la API puede subir, ver la lista y borrar. Los detalles están en [SECURITY](../../SECURITY.md).
- Si MongoDB falla justo después de guardar el archivo, este queda en el disco sin registro.
- Reconocer los primeros bytes no garantiza que el archivo esté completo o se pueda abrir.
- Cada archivo se carga entero en memoria, hasta `MAX_FILE_SIZE`.
