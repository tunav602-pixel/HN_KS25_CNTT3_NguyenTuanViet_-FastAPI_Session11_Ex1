from fastapi import FastAPI, Depends, Request, status
from database import get_db, engine
from models import Base
from sqlalchemy.orm import Session
from sqlalchemy import text
from pydantic import BaseModel
from typing import Optional
from parking_slot_services import create_parking_services, get_parking_all_services,get_parking_id_services
from response import register_exception_handlers

app = FastAPI()

Base.metadata.create_all(bind=engine)
register_exception_handlers(app)

class CreateParking(BaseModel):
    slot_code: str
    zone_name: str
    max_weight: int
    is_available: Optional[bool] = True

@app.get("/test_api")
def get_db_connect(db: Session = Depends(get_db)):
    db.execute(text('SELECT 1'))
    return {
        "message": "Success!"
    }

@app.post("/parking-slots", status_code= status.HTTP_201_CREATED)
def post_parking(new: CreateParking, request: Request, db: Session = Depends(get_db)):
    items =  create_parking_services(request, db, new.slot_code, new.zone_name, new.max_weight, new.is_available)
    return items

@app.get("/parking-slots")
def get_parking(request: Request, db: Session = Depends(get_db)):
    items = get_parking_all_services(request, db)
    return items

@app.get("/parking-slots/{slot_id}")
def get_parking_id(slot_id: int, request: Request, db: Session = Depends(get_db)):
    items = get_parking_id_services(slot_id, request, db)
    return items