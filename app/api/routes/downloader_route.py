from fastapi import APIRouter, BackgroundTasks
from app.schemas.downloader import DownloadRequest
from app.services.ytdlp_service import download_video

router = APIRouter()

@router.post("/download")
async def download(req: DownloadRequest, background: BackgroundTasks):
    background.add_task(
        download_video,
        req.url,
        req.quality,
        req.audio_only
    )
    return {"status": "Download started"}