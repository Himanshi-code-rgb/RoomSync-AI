from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Dict
from ..database import get_db
from ..models.user import User
from ..models.match import Match
from ..schemas.match import MatchResponse, MatchListResponse
from ..services.matching_service import MatchingService

router = APIRouter(prefix="/matches", tags=["matches"])

@router.get("/match-result/{user_id}", response_model=List[Dict])
def get_match_result(user_id: int, limit: int = 5, db: Session = Depends(get_db)):
    """
    Get roommate match results for a specific user.
    
    Returns best roommate matches with compatibility scores (0-100) and
    justifications for the matches.
    """
    try:
        # Check if user exists
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        # Initialize matching service
        matching_service = MatchingService()
        
        # Train model if needed
        if not matching_service.is_trained:
            matching_service.train_model(db)
        
        # Find matches
        matches = matching_service.find_matches(db, user_id, limit)
        
        if not matches:
            return []
        
        # Store matches in database
        for match_data in matches:
            # Check if match already exists
            existing_match = db.query(Match).filter(
                Match.user_id == user_id,
                Match.matched_user_id == match_data['matched_user']['id']
            ).first()
            
            if not existing_match:
                match = Match(
                    user_id=user_id,
                    matched_user_id=match_data['matched_user']['id'],
                    room_id=match_data['suggested_room']['id'] if match_data['suggested_room'] else None,
                    compatibility_score=match_data['compatibility_score'],
                    sleep_compatibility=match_data['individual_scores']['sleep_compatibility'],
                    social_compatibility=match_data['individual_scores']['social_compatibility'],
                    work_compatibility=match_data['individual_scores']['work_compatibility'],
                    cleanliness_compatibility=match_data['individual_scores']['cleanliness_compatibility'],
                    pets_compatibility=match_data['individual_scores']['pets_compatibility'],
                    match_reason=match_data['match_reason']
                )
                db.add(match)
        
        db.commit()
        
        # Return the stored matches from database instead of raw matching service data
        stored_matches = db.query(Match).filter(Match.user_id == user_id).order_by(Match.compatibility_score.desc()).limit(limit).all()
        return [match.to_dict() for match in stored_matches]
        
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error finding matches: {str(e)}"
        )

@router.get("/user/{user_id}", response_model=List[MatchResponse])
def get_user_matches(user_id: int, db: Session = Depends(get_db)):
    """Get all matches for a specific user"""
    matches = db.query(Match).filter(Match.user_id == user_id).all()
    return matches

@router.get("/", response_model=List[MatchResponse])
def get_all_matches(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get all matches with pagination"""
    matches = db.query(Match).offset(skip).limit(limit).all()
    return matches

@router.put("/{match_id}/status")
def update_match_status(match_id: int, status: str, db: Session = Depends(get_db)):
    """Update match status (pending/accepted/rejected)"""
    match = db.query(Match).filter(Match.id == match_id).first()
    if not match:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Match not found"
        )
    
    if status not in ["pending", "accepted", "rejected"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid status. Must be pending, accepted, or rejected"
        )
    
    match.match_status = status
    db.commit()
    db.refresh(match)
    
    return {"message": f"Match status updated to {status}"}

@router.post("/{match_id}/accept")
def accept_match(match_id: int, db: Session = Depends(get_db)):
    """Accept a match"""
    match = db.query(Match).filter(Match.id == match_id).first()
    if not match:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Match not found"
        )
    
    match.match_status = "accepted"
    db.commit()
    db.refresh(match)
    
    return {"message": "Match accepted successfully"}

@router.post("/{match_id}/decline")
def decline_match(match_id: int, db: Session = Depends(get_db)):
    """Decline a match"""
    match = db.query(Match).filter(Match.id == match_id).first()
    if not match:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Match not found"
        )
    
    match.match_status = "rejected"
    db.commit()
    db.refresh(match)
    
    return {"message": "Match declined successfully"}

@router.delete("/{match_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_match(match_id: int, db: Session = Depends(get_db)):
    """Delete a match"""
    match = db.query(Match).filter(Match.id == match_id).first()
    if not match:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Match not found"
        )
    
    db.delete(match)
    db.commit()
    return None 