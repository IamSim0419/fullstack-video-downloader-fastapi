from fastapi import FastAPI
from app.api.routes.downloader_route import router

# Run: uvicorn app.main:app --reload
# . venv/Scripts/activate
app = FastAPI(title="Video Downloader API")

app.include_router(router, prefix="/api")




