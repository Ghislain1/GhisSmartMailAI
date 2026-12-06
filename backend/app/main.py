from fastapi import FastAPI

from app.api.settings import router as settings_router

app = FastAPI(title="GhisSmartMailAI API")
app.include_router(settings_router)


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}
