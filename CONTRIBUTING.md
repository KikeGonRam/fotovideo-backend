# Cómo contribuir

1. Crea una rama desde `main`.
2. Instala las herramientas: `pip install -r requirements-dev.txt`.
3. Prepara el entorno con la [guía de instalación](docs/manual/INSTALACION.md).
4. Haz el cambio en la capa que corresponda; están descritas en [ARQUITECTURA](docs/referencia/ARQUITECTURA.md).
5. Añade una prueba del comportamiento que cambias.
6. Ejecuta `ruff check .`, `ruff format --check .`, `pytest --cov`.
7. Abre un PR a `main` en español. Se fusiona con el CI en verde.

No subas el archivo `.env` ni la carpeta `media/`.
Los fallos de seguridad se comunican como indica [SECURITY.md](SECURITY.md).
