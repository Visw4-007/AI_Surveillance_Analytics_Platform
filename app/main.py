# app/main.py

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pathlib import Path

from api.routes import system
from app.lifespan import lifespan
from config.settings import settings


app = FastAPI(
    title=settings.APP_NAME,
    debug=settings.DEBUG,
    lifespan=lifespan,
)

# Include API routes
app.include_router(system.router, prefix="/system", tags=["System"])

# Mount dashboard
dashboard_path = Path(__file__).resolve().parent.parent / "dashboard" / "static"

app.mount("/", StaticFiles(directory=dashboard_path, html=True), name="dashboard")