from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class FeedbackBase(BaseModel):
    user_id: int
    match_id: int
    rating: float = Field(..., ge=1, le=5)
    comments: Optional[str] = None
    feedback_type: str = "general"

class FeedbackCreate(FeedbackBase):
    pass

class FeedbackResponse(FeedbackBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True 