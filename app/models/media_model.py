from datetime import datetime


class MediaModel(dict):
    def __init__(self, filename: str, content_type: str, size: int, path: str):
        super().__init__(
            filename=filename,
            content_type=content_type,
            size=size,
            path=path,
            created_at=datetime.utcnow(),
        )
