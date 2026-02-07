from pydantic import BaseModel
from datetime import datetime


class TorrentBase(BaseModel):
    name: str
    description: str | None = None
    category: str  # "movies", "games", "music", "software", "other"
    size: int  # taille en bytes
    info_hash: str  # hash unique du torrent


class TorrentCreate(TorrentBase):
    pass


class TorrentResponse(TorrentBase):
    id: int
    seeders: int = 0
    leechers: int = 0
    downloads: int = 0
    uploaded_at: datetime
    uploader: str

    model_config = {"from_attributes": True}
