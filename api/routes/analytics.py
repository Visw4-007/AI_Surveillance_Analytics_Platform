# api/routes/analytics.py

from fastapi import APIRouter

router = APIRouter()

analytics_snapshot = {
    "unique_visitors": 0,
    "active_visitors": 0,
    "anomalies": []
}

@router.get("/snapshot")
def get_analytics_snapshot():
    return analytics_snapshot