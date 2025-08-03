from sqlalchemy import Column, Integer, String, DateTime, Text, Enum
from sqlalchemy.sql import func
from ..database import Base
import enum

class SleepTime(enum.Enum):
    EARLY = "early"
    LATE = "late"

class SocialLevel(enum.Enum):
    INTROVERT = "introvert"
    EXTROVERT = "extrovert"

class WorkHours(enum.Enum):
    NINE_TO_FIVE = "9-5"
    SHIFT = "shift"

class Cleanliness(enum.Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

class Pets(enum.Enum):
    YES = "yes"
    NO = "no"

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    phone = Column(String(20))
    
    # Roommate preferences
    sleep_time = Column(String(10), nullable=True)
    social_level = Column(String(10), nullable=True)
    work_hours = Column(String(10), nullable=True)
    cleanliness = Column(String(10), nullable=True)
    pets = Column(String(10), nullable=True)
    
    # Additional preferences
    budget_min = Column(Integer)
    budget_max = Column(Integer)
    move_in_date = Column(DateTime)
    lease_duration = Column(Integer)  # in months
    
    # Room preferences
    room_type_preference = Column(String(20))  # twin/single
    floor_preference = Column(String(20))  # any/ground/upper
    window_preference = Column(String(20))  # yes/no/any
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Voice conversation data
    voice_conversation_id = Column(String(100))
    voice_data = Column(Text)  # JSON string of voice conversation
    
    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "phone": self.phone,
            "sleep_time": self.sleep_time,
            "social_level": self.social_level,
            "work_hours": self.work_hours,
            "cleanliness": self.cleanliness,
            "pets": self.pets,
            "budget_min": self.budget_min,
            "budget_max": self.budget_max,
            "move_in_date": self.move_in_date.isoformat() if self.move_in_date else None,
            "lease_duration": self.lease_duration,
            "room_type_preference": self.room_type_preference,
            "floor_preference": self.floor_preference,
            "window_preference": self.window_preference,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "voice_conversation_id": self.voice_conversation_id
        } 