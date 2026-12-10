from pydantic import BaseModel
from typing import Union


class CameraCreate(BaseModel):
    camera_id: str
    source: Union[int, str]  # 0 for webcam, or RTSP URL


class CameraResponse(BaseModel):
    camera_id: str
    source: Union[int, str]
    status: str