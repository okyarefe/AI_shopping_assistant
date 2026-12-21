from fastapi import FastAPI

from backend.app.api import health
from backend.app.core.config import get_settings

settings = get_settings()

app = FastAPI(title=settings.app_name)
app.include_router(health.router)
