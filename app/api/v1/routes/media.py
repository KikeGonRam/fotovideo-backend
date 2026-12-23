from functools import lru_cache

from fastapi import APIRouter, Depends, File, HTTPException, Query, UploadFile

from app.core.errors import FileTooLarge, UnsupportedMediaType
from app.schemas.media_schema import MediaOut
from app.services.media_service import MediaService

router = APIRouter()


@lru_cache
def get_media_service() -> MediaService:
    """Servicio compartido; las pruebas lo sustituyen con `dependency_overrides`."""
    return MediaService()


@router.post(
    "/upload",
    response_model=MediaOut,
    responses={413: {"description": "Archivo demasiado grande"}, 415: {"description": "Tipo no permitido"}},
)
async def upload_media(file: UploadFile = File(...), service: MediaService = Depends(get_media_service)):
    try:
        return await service.upload_media(file)
    except FileTooLarge as e:
        raise HTTPException(status_code=413, detail=str(e)) from e
    except UnsupportedMediaType as e:
        raise HTTPException(status_code=415, detail=str(e)) from e
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e)) from e


@router.get("", response_model=list[MediaOut])
async def list_media(
    limit: int = Query(100, ge=1, le=500),
    skip: int = Query(0, ge=0),
    service: MediaService = Depends(get_media_service),
):
    return await service.list_media(limit=limit, skip=skip)


@router.delete("/{item_id}")
async def delete_media(item_id: str, service: MediaService = Depends(get_media_service)):
    if not await service.delete_media(item_id):
        raise HTTPException(status_code=404, detail="Item not found")
    return {"deleted": item_id}
