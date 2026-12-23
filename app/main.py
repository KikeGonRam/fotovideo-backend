from fastapi import FastAPI

from app.api.v1.router import api_router


def create_app() -> FastAPI:
    app = FastAPI(
        title="FV Media API",
        description="API para subir, listar y borrar fotos y videos (FastAPI + MongoDB).",
    )
    app.include_router(api_router, prefix="/api/v1")
    return app


app = create_app()
