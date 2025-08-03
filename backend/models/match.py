from sqlalchemy import Column, Integer, String, Float, DateTime, Text, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from ..database import Base

class Match(Base):
    __tablename__ = "matches"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    matched_user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    room_id = Column(Integer, ForeignKey("rooms.id"))
    
    # Compatibility metrics
    compatibility_score = Column(Float, nullable=False)  # 0-100
    sleep_compatibility = Column(Float)
    social_compatibility = Column(Float)
    work_compatibility = Column(Float)
    cleanliness_compatibility = Column(Float)
    pets_compatibility = Column(Float)
    
    # Match details
    match_reason = Column(Text)  # Explanation of why they're a good match
    match_status = Column(String(20), default="pending")  # pending/accepted/rejected
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    user = relationship("User", foreign_keys=[user_id])
    matched_user = relationship("User", foreign_keys=[matched_user_id])
    room = relationship("Room")
    
    def to_dict(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "matched_user_id": self.matched_user_id,
            "room_id": self.room_id,
            "compatibility_score": self.compatibility_score,
            "sleep_compatibility": self.sleep_compatibility,
            "social_compatibility": self.social_compatibility,
            "work_compatibility": self.work_compatibility,
            "cleanliness_compatibility": self.cleanliness_compatibility,
            "pets_compatibility": self.pets_compatibility,
            "match_reason": self.match_reason,
            "match_status": self.match_status,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "matched_user": self.matched_user.to_dict() if self.matched_user else None,
            "room": self.room.to_dict() if self.room else None
        } 