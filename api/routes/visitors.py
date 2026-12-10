from fastapi import APIRouter
from database.session import SessionLocal, engine
from database.models import Visitor

router = APIRouter()


@router.get("/")
def get_visitors():
    

    db = SessionLocal()
    visitors = db.query(Visitor).all()
    db.close()

    return [
        {
            "id": v.id,
            "identity": v.identity,
            "created_at": v.created_at,
        }
        for v in visitors
    ]