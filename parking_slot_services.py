from sqlalchemy.orm import Session
from models import ParkingModels
from fastapi import HTTPException, status, Request
from response import create_response

def create_parking_services(request: Request, db: Session, slot_code: str, zone_name: str, max_weight: int, is_available: bool):
    check_parking = db.query(ParkingModels).filter(ParkingModels.slot_code == slot_code).first()
    if check_parking:
        raise HTTPException (
            status_code = status.HTTP_400_BAD_REQUEST,
            detail= "Mã vị trí đỗ đã tồn tại" 
        )
    
    new_parking = ParkingModels(
        slot_code=slot_code,
        zone_name=zone_name,
        max_weight=max_weight,
        is_available=is_available
    )

    db.add(new_parking)
    db.commit()
    db.refresh(new_parking)

    parking_data = {
        "id": new_parking.id,
        "slot_code": new_parking.slot_code,
        "zone_name": new_parking.zone_name,
        "max_weight": new_parking.max_weight,
        "is_available": new_parking.is_available
    }

    return create_response(request, status.HTTP_201_CREATED, "Thêm mới vị trí đỗ thành công", parking_data)

def get_parking_all_services(request: Request, db: Session):
    list_oj = db.query(ParkingModels).all()
    list_data = [
        {
            "id": item.id,
            "slot_code": item.slot_code,
            "zone_name": item.zone_name,
            "max_weight": item.max_weight,
            "is_available": item.is_available
        }
        for item in list_oj
    ]
    return create_response(request, status.HTTP_200_OK, "Danh sách bãi đỗ: " , list_data)

def get_parking_id_services(slot_id: int, request: Request, db: Session):
    list_oj = db.query(ParkingModels).filter(ParkingModels.id == slot_id).first()
    if not list_oj:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail = "Không tìm thấy bãi đỗ"
        )
    list_data = {
            "id": list_oj.id,
            "slot_code": list_oj.slot_code,
            "zone_name": list_oj.zone_name,
            "max_weight": list_oj.max_weight,
            "is_available": list_oj.is_available
        }

    return create_response(request, status.HTTP_200_OK, "Danh sách bãi đỗ: " , list_data)



