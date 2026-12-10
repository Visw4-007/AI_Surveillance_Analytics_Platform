# api/routes/health.py

from fastapi import APIRouter
import platform
import torch
import psutil

router = APIRouter()


@router.get("/")
def health_check():
    return {
        "status": "ok",
        "service": "AI Surveillance Analytics Platform"
    }


@router.get("/info")
def system_info():
    return {
        "status": "ok",
        "platform": platform.system(),
        "platform_release": platform.release(),
        "python_version": platform.python_version(),
        "cpu_count": psutil.cpu_count(),
        "memory_gb": round(psutil.virtual_memory().available