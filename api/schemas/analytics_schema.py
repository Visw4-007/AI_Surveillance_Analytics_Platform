# api/schemas/analytics_schema.py

from pydantic import BaseModel
from typing import List

class AnalyticsSnapshot(BaseModel):
    unique_visitors: int
    active_visitors: int
    anomalies: List[str]