from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.mails import router as mails_router
from app.api.settings import router as settings_router
from app.core.config import get_cors_origins

app = FastAPI(title="GhisSmartMailAI API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=get_cors_origins(),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(settings_router)
app.include_router(mails_router, prefix="/api")


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}
