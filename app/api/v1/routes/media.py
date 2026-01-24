from typing import List
from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from app.schemas.media_schema import MediaOut
from app.services.media_service import MediaService

router = APIRouter()
service = MediaService()


@router.post("/upload", response_model=MediaOut)
async def upload_media(file: UploadFile = File(...)):
    try:
        media = await service.upload_media(file)
        return media
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("", response_model=List[MediaOut])
async def list_media():
    items = await service.list_media()
    return items


@router.delete("/{item_id}")
async def delete_media(item_id: str):
    ok = await service.delete_media(item_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"deleted": item_id}
