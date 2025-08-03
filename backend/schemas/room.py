from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class RoomBase(BaseModel):
    room_number: str
    room_type: str
    capacity: int
    floor: int
    has_window: bool = True
    is_available: bool = True
    preferred_sleep_time: Optional[str] = None
    preferred_social_level: Optional[str] = None
    preferred_work_hours: Optional[str] = None
    preferred_cleanliness: Optional[str] = None
    pets_allowed: bool = False
    monthly_rent: int
    description: Optional[str] = None
    amenities: Optional[str] = None

class RoomCreate(RoomBase):
    pass

class RoomUpdate(BaseModel):
    room_number: Optional[str] = None
    room_type: Optional[str] = None
    capacity: Optional[int] = None
    current_occupancy: Optional[int] = None
    floor: Optional[int] = None
    has_window: Optional[bool] = None
    is_available: Optional[bool] = None
    preferred_sleep_time: Optional[str] = None
    preferred_social_level: Optional[str] = None
    preferred_work_hours: Optional[str] = None
    preferred_cleanliness: Optional[str] = None
    pets_allowed: Optional[bool] = None
    monthly_rent: Optional[int] = None
    description: Optional[str] = None
    amenities: Optional[str] = None

class RoomResponse(RoomBase):
    id: int
    current_occupancy: int
    created_at: datetime
    
    class Config:
        from_attributes = True 