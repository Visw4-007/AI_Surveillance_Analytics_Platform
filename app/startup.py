from services.camera_service import CameraService
from utils.logger import get_logger

logger = get_logger(__name__)

_camera_service = None


async def startup_event():
    global _camera_service

    logger.info("Starting AI Surveillance Platform...")

    # Initialize CameraService (pipeline loads inside it)
    _camera_service = CameraService()

    logger.info("Services initialized successfully.")


async def shutdown_event():
    global _camera_service

    logger.info("Shutting down AI Surveillance Platform...")

    if _camera_service:
        _camera_service.stop_all()

    logger.info("Shutdown complete.")


def get_camera_service():
    return _camera_service