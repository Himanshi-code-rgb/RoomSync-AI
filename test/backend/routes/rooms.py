from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Dict
from ..database import get_db
from ..models.room import Room
from ..models.user import User
from ..schemas.room import RoomCreate, RoomResponse, RoomUpdate
from ..services.room_service import RoomService

router = APIRouter(prefix="/rooms", tags=["rooms"])

@router.get("/", response_model=List[RoomResponse])
def get_all_rooms(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get all rooms with pagination"""
    rooms = db.query(Room).offset(skip).limit(limit).all()
    return rooms

@router.get("/available", response_model=List[RoomResponse])
def get_available_rooms(db: Session = Depends(get_db)):
    """Get all available rooms"""
    room_service = RoomService()
    rooms = room_service.get_available_rooms(db)
    return rooms

@router.get("/{room_id}", response_model=RoomResponse)
def get_room(room_id: int, db: Session = Depends(get_db)):
    """Get room by ID"""
    room_service = RoomService()
    room = room_service.get_room_by_id(db, room_id)
    if not room:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Room not found"
        )
    return room

@router.post("/", response_model=RoomResponse, status_code=status.HTTP_201_CREATED)
def create_room(room_data: RoomCreate, db: Session = Depends(get_db)):
    """Create a new room"""
    try:
        room_service = RoomService()
        room = room_service.create_room(db, room_data.dict())
        if not room:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Error creating room"
            )
        return room
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error creating room: {str(e)}"
        )

@router.put("/{room_id}", response_model=RoomResponse)
def update_room(room_id: int, room_data: RoomUpdate, db: Session = Depends(get_db)):
    """Update room information"""
    room_service = RoomService()
    room = room_service.update_room(db, room_id, room_data.dict(exclude_unset=True))
    if not room:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Room not found"
        )
    return room

@router.delete("/{room_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_room(room_id: int, db: Session = Depends(get_db)):
    """Delete a room"""
    room = db.query(Room).filter(Room.id == room_id).first()
    if not room:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Room not found"
        )
    
    db.delete(room)
    db.commit()
    return None

@router.get("/compatible/{user_id}", response_model=List[Dict])
def get_compatible_rooms(user_id: int, db: Session = Depends(get_db)):
    """Get rooms compatible with user preferences"""
    try:
        # Get user
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        room_service = RoomService()
        compatible_rooms = room_service.find_compatible_rooms(db, user)
        return compatible_rooms
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error finding compatible rooms: {str(e)}"
        )

@router.post("/assign/{user_id}/{room_id}")
def assign_user_to_room(user_id: int, room_id: int, db: Session = Depends(get_db)):
    """Assign a user to a room"""
    try:
        room_service = RoomService()
        success = room_service.assign_user_to_room(db, user_id, room_id)
        
        if not success:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Could not assign user to room. Room may be full or unavailable."
            )
        
        return {"message": f"User {user_id} successfully assigned to room {room_id}"}
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error assigning user to room: {str(e)}"
        )

@router.post("/remove/{user_id}/{room_id}")
def remove_user_from_room(user_id: int, room_id: int, db: Session = Depends(get_db)):
    """Remove a user from a room"""
    try:
        room_service = RoomService()
        success = room_service.remove_user_from_room(db, user_id, room_id)
        
        if not success:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Could not remove user from room"
            )
        
        return {"message": f"User {user_id} successfully removed from room {room_id}"}
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error removing user from room: {str(e)}"
        )

@router.get("/statistics/overview")
def get_room_statistics(db: Session = Depends(get_db)):
    """Get room statistics and overview"""
    try:
        room_service = RoomService()
        stats = room_service.get_room_statistics(db)
        return stats
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error getting room statistics: {str(e)}"
        ) 