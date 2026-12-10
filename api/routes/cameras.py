from fastapi import APIRouter, Depends
from api.schemas.camera_schema import CameraCreate
from app.startup import get_camera_service

router = APIRouter()  # ← NO prefix here


@router.post("/")
def add_camera(
    camera: CameraCreate,
    camera_service = Depends(get_camera_service)
):
    camera_service.add_camera(
        camera_id=camera.camera_id,
        source=camera.source
    )
    return f"Camera {camera.camera_id} added successfully"


@router.get("/")
def list_cameras(
    camera_service = Depends(get_camera_service)
):
    return camera_service.list_cameras()