from contextlib import asynccontextmanager
from fastapi import FastAPI

from app.startup import startup_event, shutdown_event


@asynccontextmanager
async def lifespan(app: FastAPI):
    await startup_event()
    yield
    await shutdown_event()