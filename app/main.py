from fastapi import FastAPI

from app.core.config import settings
from app.api.routes import health, conversations


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.DEBUG
)

app.include_router(
    health.router,
    prefix="/api/v1"
)

app.include_router(
    conversations.router,
    prefix="/api/v1/conversations",
    tags=["Conversations"]
)


@app.get("/")
async def root():
    return {
        "message": "Welcome to AI Receptionist Brain"
    }