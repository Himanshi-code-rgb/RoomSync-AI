from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from ..models.user import SleepTime, SocialLevel, WorkHours, Cleanliness, Pets

class UserBase(BaseModel):
    name: str
    email: str
    phone: Optional[str] = None
    sleep_time: Optional[str] = None
    social_level: Optional[str] = None
    work_hours: Optional[str] = None
    cleanliness: Optional[str] = None
    pets: Optional[str] = None
    budget_min: Optional[int] = None
    budget_max: Optional[int] = None
    move_in_date: Optional[datetime] = None
    lease_duration: Optional[int] = None
    room_type_preference: Optional[str] = None
    floor_preference: Optional[str] = None
    window_preference: Optional[str] = None

class UserCreate(UserBase):
    voice_conversation_id: Optional[str] = None
    voice_data: Optional[str] = None

class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    sleep_time: Optional[str] = None
    social_level: Optional[str] = None
    work_hours: Optional[str] = None
    cleanliness: Optional[str] = None
    pets: Optional[str] = None
    budget_min: Optional[int] = None
    budget_max: Optional[int] = None
    move_in_date: Optional[datetime] = None
    lease_duration: Optional[int] = None
    room_type_preference: Optional[str] = None
    floor_preference: Optional[str] = None
    window_preference: Optional[str] = None

class UserResponse(UserBase):
    id: int
    created_at: datetime
    voice_conversation_id: Optional[str] = None
    
    class Config:
        from_attributes = True 