from sqlalchemy.orm import Session
from typing import List, Optional, Dict
from ..models.room import Room
from ..models.user import User

class RoomService:
    def __init__(self):
        pass
    
    def get_available_rooms(self, db: Session) -> List[Room]:
        """Get all available rooms"""
        return db.query(Room).filter(Room.is_available == True).all()
    
    def get_room_by_id(self, db: Session, room_id: int) -> Optional[Room]:
        """Get room by ID"""
        return db.query(Room).filter(Room.id == room_id).first()
    
    def get_rooms_by_type(self, db: Session, room_type: str) -> List[Room]:
        """Get rooms by type (twin/single)"""
        return db.query(Room).filter(
            Room.room_type == room_type,
            Room.is_available == True
        ).all()
    
    def find_compatible_rooms(self, db: Session, user: User) -> List[Dict]:
        """Find rooms compatible with user preferences"""
        available_rooms = self.get_available_rooms(db)
        compatible_rooms = []
        
        for room in available_rooms:
            is_compatible, reason = room.is_compatible_with_user(user)
            if is_compatible:
                room_data = room.to_dict()
                room_data['compatibility_reason'] = reason
                compatible_rooms.append(room_data)
        
        # Sort by compatibility score (simple heuristic)
        compatible_rooms.sort(key=lambda x: self._calculate_room_score(x, user), reverse=True)
        
        return compatible_rooms
    
    def _calculate_room_score(self, room_data: Dict, user: User) -> float:
        """Calculate a simple compatibility score for room"""
        score = 0.0
        
        # Room type preference
        if user.room_type_preference and user.room_type_preference == room_data['room_type']:
            score += 0.3
        
        # Floor preference
        if user.floor_preference:
            if user.floor_preference == "ground" and room_data['floor'] == 1:
                score += 0.2
            elif user.floor_preference == "upper" and room_data['floor'] > 1:
                score += 0.2
        
        # Window preference
        if user.window_preference:
            if user.window_preference == "yes" and room_data['has_window']:
                score += 0.2
            elif user.window_preference == "no" and not room_data['has_window']:
                score += 0.2
        
        # Budget preference
        if user.budget_min and user.budget_max:
            if room_data['monthly_rent'] >= user.budget_min and room_data['monthly_rent'] <= user.budget_max:
                score += 0.3
        
        return score
    
    def assign_user_to_room(self, db: Session, user_id: int, room_id: int) -> bool:
        """Assign a user to a room"""
        try:
            room = self.get_room_by_id(db, room_id)
            if not room or not room.is_available:
                return False
            
            # Check if room has capacity
            if room.current_occupancy >= room.capacity:
                return False
            
            # Update room occupancy
            room.current_occupancy += 1
            
            # Mark room as unavailable if at capacity
            if room.current_occupancy >= room.capacity:
                room.is_available = False
            
            db.commit()
            return True
            
        except Exception as e:
            db.rollback()
            print(f"Error assigning user to room: {e}")
            return False
    
    def remove_user_from_room(self, db: Session, user_id: int, room_id: int) -> bool:
        """Remove a user from a room"""
        try:
            room = self.get_room_by_id(db, room_id)
            if not room:
                return False
            
            # Update room occupancy
            if room.current_occupancy > 0:
                room.current_occupancy -= 1
                
                # Mark room as available if below capacity
                if room.current_occupancy < room.capacity:
                    room.is_available = True
                
                db.commit()
                return True
            
            return False
            
        except Exception as e:
            db.rollback()
            print(f"Error removing user from room: {e}")
            return False
    
    def create_room(self, db: Session, room_data: Dict) -> Optional[Room]:
        """Create a new room"""
        try:
            room = Room(**room_data)
            db.add(room)
            db.commit()
            db.refresh(room)
            return room
            
        except Exception as e:
            db.rollback()
            print(f"Error creating room: {e}")
            return None
    
    def update_room(self, db: Session, room_id: int, room_data: Dict) -> Optional[Room]:
        """Update room information"""
        try:
            room = self.get_room_by_id(db, room_id)
            if not room:
                return None
            
            for key, value in room_data.items():
                if hasattr(room, key):
                    setattr(room, key, value)
            
            db.commit()
            db.refresh(room)
            return room
            
        except Exception as e:
            db.rollback()
            print(f"Error updating room: {e}")
            return None
    
    def get_room_statistics(self, db: Session) -> Dict:
        """Get room statistics"""
        total_rooms = db.query(Room).count()
        available_rooms = db.query(Room).filter(Room.is_available == True).count()
        occupied_rooms = total_rooms - available_rooms
        
        # Room type breakdown
        twin_rooms = db.query(Room).filter(Room.room_type == "twin").count()
        single_rooms = db.query(Room).filter(Room.room_type == "single").count()
        
        # Floor breakdown
        ground_floor = db.query(Room).filter(Room.floor == 1).count()
        upper_floors = db.query(Room).filter(Room.floor > 1).count()
        
        return {
            "total_rooms": total_rooms,
            "available_rooms": available_rooms,
            "occupied_rooms": occupied_rooms,
            "occupancy_rate": round((occupied_rooms / total_rooms * 100), 2) if total_rooms > 0 else 0,
            "room_types": {
                "twin": twin_rooms,
                "single": single_rooms
            },
            "floors": {
                "ground": ground_floor,
                "upper": upper_floors
            }
        } 