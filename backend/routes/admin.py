from fastapi import APIRouter, Depends, HTTPException, status, Header
from sqlalchemy.orm import Session
from typing import List, Dict, Optional
import os
from ..database import get_db
from ..models.user import User
from ..models.room import Room
from ..models.match import Match
from ..models.feedback import Feedback
from ..services.room_service import RoomService

router = APIRouter(prefix="/admin", tags=["admin"])

# Admin API key (in production, this should be stored securely)
ADMIN_API_KEY = os.getenv("ADMIN_API_KEY", "admin-secret-key-2024")

def verify_admin_api_key(x_api_key: str = Header(...)):
    """Verify admin API key"""
    if x_api_key != ADMIN_API_KEY:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API key"
        )
    return x_api_key

@router.get("/logs", response_model=Dict)
def get_admin_logs(
    db: Session = Depends(get_db),
    api_key: str = Depends(verify_admin_api_key)
):
    """
    Admin dashboard endpoint that returns all user profiles, match results, 
    and assigned rooms in structured JSON format.
    """
    try:
        # Get all users
        users = db.query(User).all()
        users_data = [user.to_dict() for user in users]
        
        # Get all rooms
        rooms = db.query(Room).all()
        rooms_data = [room.to_dict() for room in rooms]
        
        # Get all matches
        matches = db.query(Match).all()
        matches_data = [match.to_dict() for match in matches]
        
        # Get all feedback
        feedback = db.query(Feedback).all()
        feedback_data = [f.to_dict() for f in feedback]
        
        # Get room statistics
        room_service = RoomService()
        room_stats = room_service.get_room_statistics(db)
        
        # Calculate match statistics
        total_matches = len(matches_data)
        accepted_matches = len([m for m in matches_data if m['match_status'] == 'accepted'])
        pending_matches = len([m for m in matches_data if m['match_status'] == 'pending'])
        rejected_matches = len([m for m in matches_data if m['match_status'] == 'rejected'])
        
        # Calculate average compatibility score
        avg_compatibility = 0
        if total_matches > 0:
            avg_compatibility = sum(m['compatibility_score'] for m in matches_data) / total_matches
        
        return {
            "summary": {
                "total_users": len(users_data),
                "total_rooms": len(rooms_data),
                "total_matches": total_matches,
                "accepted_matches": accepted_matches,
                "pending_matches": pending_matches,
                "rejected_matches": rejected_matches,
                "average_compatibility_score": round(avg_compatibility, 2),
                "total_feedback": len(feedback_data)
            },
            "room_statistics": room_stats,
            "users": users_data,
            "rooms": rooms_data,
            "matches": matches_data,
            "feedback": feedback_data
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error retrieving admin logs: {str(e)}"
        )

@router.get("/users", response_model=List[Dict])
def get_all_users_admin(
    db: Session = Depends(get_db),
    api_key: str = Depends(verify_admin_api_key)
):
    """Get all users with detailed information"""
    users = db.query(User).all()
    return [user.to_dict() for user in users]

@router.get("/rooms", response_model=List[Dict])
def get_all_rooms_admin(
    db: Session = Depends(get_db),
    api_key: str = Depends(verify_admin_api_key)
):
    """Get all rooms with detailed information"""
    rooms = db.query(Room).all()
    return [room.to_dict() for room in rooms]

@router.get("/matches", response_model=List[Dict])
def get_all_matches_admin(
    db: Session = Depends(get_db),
    api_key: str = Depends(verify_admin_api_key)
):
    """Get all matches with detailed information"""
    matches = db.query(Match).all()
    return [match.to_dict() for match in matches]

@router.get("/feedback", response_model=List[Dict])
def get_all_feedback_admin(
    db: Session = Depends(get_db),
    api_key: str = Depends(verify_admin_api_key)
):
    """Get all feedback with detailed information"""
    feedback = db.query(Feedback).all()
    return [f.to_dict() for f in feedback]

@router.get("/statistics", response_model=Dict)
def get_system_statistics(
    db: Session = Depends(get_db),
    api_key: str = Depends(verify_admin_api_key)
):
    """Get comprehensive system statistics"""
    try:
        # User statistics
        total_users = db.query(User).count()
        users_with_voice_data = db.query(User).filter(User.voice_conversation_id.isnot(None)).count()
        
        # Room statistics
        room_service = RoomService()
        room_stats = room_service.get_room_statistics(db)
        
        # Match statistics
        total_matches = db.query(Match).count()
        accepted_matches = db.query(Match).filter(Match.match_status == "accepted").count()
        pending_matches = db.query(Match).filter(Match.match_status == "pending").count()
        rejected_matches = db.query(Match).filter(Match.match_status == "rejected").count()
        
        # Feedback statistics
        total_feedback = db.query(Feedback).count()
        avg_rating = 0
        if total_feedback > 0:
            avg_rating = db.query(Feedback.rating).all()
            avg_rating = sum(r[0] for r in avg_rating) / total_feedback
        
        # Compatibility statistics
        matches_with_scores = db.query(Match).filter(Match.compatibility_score.isnot(None)).all()
        avg_compatibility = 0
        if matches_with_scores:
            avg_compatibility = sum(m.compatibility_score for m in matches_with_scores) / len(matches_with_scores)
        
        return {
            "user_statistics": {
                "total_users": total_users,
                "users_with_voice_data": users_with_voice_data,
                "voice_adoption_rate": round((users_with_voice_data / total_users * 100), 2) if total_users > 0 else 0
            },
            "room_statistics": room_stats,
            "match_statistics": {
                "total_matches": total_matches,
                "accepted_matches": accepted_matches,
                "pending_matches": pending_matches,
                "rejected_matches": rejected_matches,
                "acceptance_rate": round((accepted_matches / total_matches * 100), 2) if total_matches > 0 else 0,
                "average_compatibility_score": round(avg_compatibility, 2)
            },
            "feedback_statistics": {
                "total_feedback": total_feedback,
                "average_rating": round(avg_rating, 2)
            }
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error retrieving system statistics: {str(e)}"
        )

@router.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user_admin(
    user_id: int,
    db: Session = Depends(get_db),
    api_key: str = Depends(verify_admin_api_key)
):
    """Delete a user (admin only)"""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    db.delete(user)
    db.commit()
    return None

@router.delete("/rooms/{room_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_room_admin(
    room_id: int,
    db: Session = Depends(get_db),
    api_key: str = Depends(verify_admin_api_key)
):
    """Delete a room (admin only)"""
    room = db.query(Room).filter(Room.id == room_id).first()
    if not room:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Room not found"
        )
    
    db.delete(room)
    db.commit()
    return None 