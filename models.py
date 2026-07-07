from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class ParkingModels(Base):
    __tablename__ = "parking_slots"
    id = Column(Integer, autoincrement= True, primary_key= True)
    slot_code = Column(String(50), nullable = True)
    zone_name = Column(String(255), nullable = True)
    max_weight = Column(Integer, nullable = True )
    is_available = Column(Boolean, default = True)

    