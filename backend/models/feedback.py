from sqlalchemy import Column, Integer, String, Float, DateTime, Text, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from ..database import Base

class Feedback(Base):
    __tablename__ = "feedback"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    match_id = Column(Integer, ForeignKey("matches.id"), nullable=False)
    
    # Rating and feedback
    rating = Column(Float, nullable=False)  # 1-5 stars
    comments = Column(Text)
    feedback_type = Column(String(20), default="general")  # general/roommate/room
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    user = relationship("User")
    match = relationship("Match")
    
    def to_dict(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "match_id": self.match_id,
            "rating": self.rating,
            "comments": self.comments,
            "feedback_type": self.feedback_type,
            "created_at": self.created_at.isoformat() if self.created_at else None
        } 