from fastapi import APIRouter, HTTPException, Query
from app.schemas.torrent import TorrentCreate, TorrentResponse
from datetime import datetime

router = APIRouter(prefix="/torrents", tags=["Torrents"])

fake_db: list[dict] = [
    {
        "id": 1,
        "name": "Ubuntu 24.04 LTS",
        "description": "ISO officielle Ubuntu Desktop",
        "category": "software",
        "size": 4_700_000_000,
        "info_hash": "a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4e5f6a1b2",
        "seeders": 1500,
        "leechers": 200,
        "downloads": 50000,
        "uploaded_at": datetime(2024, 4, 25),
        "uploader": "canonical",
    },
    {
        "id": 2,
        "name": "Blender 4.1",
        "description": "Logiciel de modélisation 3D open source",
        "category": "software",
        "size": 350_000_000,
        "info_hash": "b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3",
        "seeders": 800,
        "leechers": 50,
        "downloads": 25000,
        "uploaded_at": datetime(2024, 3, 15),
        "uploader": "blender_foundation",
    },
]


# GET /torrents — Liste avec recherche et filtres
@router.get("/", response_model=list[TorrentResponse])
async def list_torrents(
    search: str | None = Query(None, description="Recherche par nom"),
    category: str | None = Query(None, description="Filtrer par catégorie"),
    sort_by: str = Query("uploaded_at", description="Trier par: name, seeders, size, uploaded_at"),
    limit: int = Query(20, ge=1, le=100),
    offset: int = Query(0, ge=0),
):
    results = fake_db.copy()

    # Recherche
    if search:
        results = [t for t in results if search.lower() in t["name"].lower()]

    # Filtre catégorie
    if category:
        results = [t for t in results if t["category"] == category]

    # Tri
    if sort_by in ("name", "seeders", "size", "uploaded_at"):
        results.sort(key=lambda t: t[sort_by], reverse=(sort_by != "name"))

    # Pagination
    return results[offset : offset + limit]


# GET /torrents/{id} — Détail d'un torrent
@router.get("/{torrent_id}", response_model=TorrentResponse)
async def get_torrent(torrent_id: int):
    torrent = next((t for t in fake_db if t["id"] == torrent_id), None)
    if not torrent:
        raise HTTPException(status_code=404, detail="Torrent non trouvé")
    return torrent


# POST /torrents — Ajouter un torrent
@router.post("/", response_model=TorrentResponse, status_code=201)
async def create_torrent(torrent: TorrentCreate):
    # Vérifie doublon
    if any(t["info_hash"] == torrent.info_hash for t in fake_db):
        raise HTTPException(status_code=409, detail="Ce torrent existe déjà")

    new_torrent = {
        "id": max(t["id"] for t in fake_db) + 1 if fake_db else 1,
        **torrent.model_dump(),
        "seeders": 0,
        "leechers": 0,
        "downloads": 0,
        "uploaded_at": datetime.now(),
        "uploader": "anonymous",
    }
    fake_db.append(new_torrent)
    return new_torrent


# DELETE /torrents/{id} — Supprimer un torrent
@router.delete("/{torrent_id}", status_code=204)
async def delete_torrent(torrent_id: int):
    torrent = next((t for t in fake_db if t["id"] == torrent_id), None)
    if not torrent:
        raise HTTPException(status_code=404, detail="Torrent non trouvé")
    fake_db.remove(torrent)
