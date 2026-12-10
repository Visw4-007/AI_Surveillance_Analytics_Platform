from fastapi import APIRouter
import platform
import psutil
import torch

router = APIRouter()


@router.get("/")
def system_status():
    return {
        "status": "ok",
        "service": "AI Surveillance Analytics Platform"
    }


@router.get("/info")
def system_info():
    return {
        "status": "ok",
        "os": platform.system(),
        "os_version": platform.release(),
        "python_version": platform.python_version(),
        "cpu_cores": psutil.cpu_count(logical=True),
        "memory_total_gb": round(psutil.virtual_memory().total / (1024**3), 2),
        "memory_used_percent": psutil.virtual_memory().percent,
        "gpu_available": torch.cuda.is_available(),
        "gpu_name": torch.cuda.get_device_name(0) if torch.cuda.is_available() else "CPU",
    }