from pydantic import BaseModel
from datetime import datetime


class MediaOut(BaseModel):
    id: str
    filename: str
    content_type: str
    size: int
    path: str
    created_at: datetime

    model_config = {
        "from_attributes": True
    }
