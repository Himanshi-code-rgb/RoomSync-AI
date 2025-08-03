from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class MatchBase(BaseModel):
    user_id: int
    matched_user_id: int
    room_id: Optional[int] = None
    compatibility_score: float
    match_reason: Optional[str] = None
    match_status: str = "pending"

class MatchCreate(MatchBase):
    sleep_compatibility: Optional[float] = None
    social_compatibility: Optional[float] = None
    work_compatibility: Optional[float] = None
    cleanliness_compatibility: Optional[float] = None
    pets_compatibility: Optional[float] = None

class MatchResponse(MatchBase):
    id: int
    sleep_compatibility: Optional[float] = None
    social_compatibility: Optional[float] = None
    work_compatibility: Optional[float] = None
    cleanliness_compatibility: Optional[float] = None
    pets_compatibility: Optional[float] = None
    created_at: datetime
    matched_user: Optional[dict] = None
    room: Optional[dict] = None
    
    class Config:
        from_attributes = True

class MatchListResponse(BaseModel):
    matches: List[MatchResponse]
    total_count: int 