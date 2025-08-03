from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text
from sqlalchemy.sql import func
from ..database import Base

class Room(Base):
    __tablename__ = "rooms"

    id = Column(Integer, primary_key=True, index=True)
    room_number = Column(String(20), unique=True, nullable=False)
    room_type = Column(String(20), nullable=False)  # twin/single
    capacity = Column(Integer, nullable=False)
    current_occupancy = Column(Integer, default=0)
    
    # Room features
    floor = Column(Integer, nullable=False)
    has_window = Column(Boolean, default=True)
    is_available = Column(Boolean, default=True)
    
    # Room preferences/requirements
    preferred_sleep_time = Column(String(20))  # early/late/any
    preferred_social_level = Column(String(20))  # introvert/extrovert/any
    preferred_work_hours = Column(String(20))  # 9-5/shift/any
    preferred_cleanliness = Column(String(20))  # low/medium/high/any
    pets_allowed = Column(Boolean, default=False)
    
    # Pricing
    monthly_rent = Column(Integer, nullable=False)
    
    # Additional info
    description = Column(Text)
    amenities = Column(Text)  # JSON string of amenities
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    def to_dict(self):
        return {
            "id": self.id,
            "room_number": self.room_number,
            "room_type": self.room_type,
            "capacity": self.capacity,
            "current_occupancy": self.current_occupancy,
            "floor": self.floor,
            "has_window": self.has_window,
            "is_available": self.is_available,
            "preferred_sleep_time": self.preferred_sleep_time,
            "preferred_social_level": self.preferred_social_level,
            "preferred_work_hours": self.preferred_work_hours,
            "preferred_cleanliness": self.preferred_cleanliness,
            "pets_allowed": self.pets_allowed,
            "monthly_rent": self.monthly_rent,
            "description": self.description,
            "amenities": self.amenities,
            "created_at": self.created_at.isoformat() if self.created_at else None
        }
    
    def is_compatible_with_user(self, user):
        """Check if room is compatible with user preferences"""
        # Check capacity
        if self.current_occupancy >= self.capacity:
            return False, "Room is at full capacity"
        
        # Check pets
        if user.pets.value == "yes" and not self.pets_allowed:
            return False, "Pets not allowed in this room"
        
        # Check room type preference
        if user.room_type_preference and user.room_type_preference != self.room_type:
            return False, f"Room type mismatch: user prefers {user.room_type_preference}, room is {self.room_type}"
        
        # Check floor preference
        if user.floor_preference:
            if user.floor_preference == "ground" and self.floor > 1:
                return False, "User prefers ground floor"
            elif user.floor_preference == "upper" and self.floor == 1:
                return False, "User prefers upper floor"
        
        # Check window preference
        if user.window_preference:
            if user.window_preference == "yes" and not self.has_window:
                return False, "User requires window, room has none"
            elif user.window_preference == "no" and self.has_window:
                return False, "User prefers no window, room has window"
        
        return True, "Compatible" 