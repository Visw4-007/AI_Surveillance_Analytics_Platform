# api/schemas/visitor_schema.py

from pydantic import BaseModel
from datetime import datetime

class VisitorSchema(BaseModel):
    id: int
    identity: str
    created_at: datetime

    class Config:
        from_attributes = True