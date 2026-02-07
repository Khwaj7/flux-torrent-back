from fastapi import FastAPI
from app.routers.torrent import router as router_torrent
from app.routers.user import router as user_router


app = FastAPI(
    title="Torrent API",
    version="0.1.0",
    description="API pour référencer et télécharger des torrents",
)

app.include_router(router_torrent)
app.include_router(user_router)

@app.get("/health")
async def health_check():
    return {"status": "ok"}
