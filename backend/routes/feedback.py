from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db
from ..models.feedback import Feedback
from ..models.match import Match
from ..schemas.feedback import FeedbackCreate, FeedbackResponse

router = APIRouter(prefix="/feedback", tags=["feedback"])

@router.post("/", response_model=FeedbackResponse, status_code=status.HTTP_201_CREATED)
def create_feedback(feedback_data: FeedbackCreate, db: Session = Depends(get_db)):
    """
    Submit feedback for a match.
    
    Allows users to rate and comment on their roommate matches.
    """
    try:
        # Verify that the match exists
        match = db.query(Match).filter(Match.id == feedback_data.match_id).first()
        if not match:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Match not found"
            )
        
        # Check if feedback already exists for this user and match
        existing_feedback = db.query(Feedback).filter(
            Feedback.user_id == feedback_data.user_id,
            Feedback.match_id == feedback_data.match_id
        ).first()
        
        if existing_feedback:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Feedback already exists for this user and match"
            )
        
        # Create new feedback
        feedback = Feedback(**feedback_data.dict())
        db.add(feedback)
        db.commit()
        db.refresh(feedback)
        
        return feedback
        
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error creating feedback: {str(e)}"
        )

@router.get("/{feedback_id}", response_model=FeedbackResponse)
def get_feedback(feedback_id: int, db: Session = Depends(get_db)):
    """Get feedback by ID"""
    feedback = db.query(Feedback).filter(Feedback.id == feedback_id).first()
    if not feedback:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Feedback not found"
        )
    return feedback

@router.get("/user/{user_id}", response_model=List[FeedbackResponse])
def get_user_feedback(user_id: int, db: Session = Depends(get_db)):
    """Get all feedback submitted by a specific user"""
    feedback = db.query(Feedback).filter(Feedback.user_id == user_id).all()
    return feedback

@router.get("/match/{match_id}", response_model=List[FeedbackResponse])
def get_match_feedback(match_id: int, db: Session = Depends(get_db)):
    """Get all feedback for a specific match"""
    feedback = db.query(Feedback).filter(Feedback.match_id == match_id).all()
    return feedback

@router.get("/", response_model=List[FeedbackResponse])
def get_all_feedback(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get all feedback with pagination"""
    feedback = db.query(Feedback).offset(skip).limit(limit).all()
    return feedback

@router.put("/{feedback_id}", response_model=FeedbackResponse)
def update_feedback(feedback_id: int, feedback_data: FeedbackCreate, db: Session = Depends(get_db)):
    """Update feedback"""
    feedback = db.query(Feedback).filter(Feedback.id == feedback_id).first()
    if not feedback:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Feedback not found"
        )
    
    # Update feedback fields
    feedback.rating = feedback_data.rating
    feedback.comments = feedback_data.comments
    feedback.feedback_type = feedback_data.feedback_type
    
    db.commit()
    db.refresh(feedback)
    return feedback

@router.delete("/{feedback_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_feedback(feedback_id: int, db: Session = Depends(get_db)):
    """Delete feedback"""
    feedback = db.query(Feedback).filter(Feedback.id == feedback_id).first()
    if not feedback:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Feedback not found"
        )
    
    db.delete(feedback)
    db.commit()
    return None

@router.get("/statistics/overview")
def get_feedback_statistics(db: Session = Depends(get_db)):
    """Get feedback statistics"""
    try:
        total_feedback = db.query(Feedback).count()
        
        if total_feedback == 0:
            return {
                "total_feedback": 0,
                "average_rating": 0,
                "rating_distribution": {},
                "feedback_type_distribution": {}
            }
        
        # Calculate average rating
        ratings = db.query(Feedback.rating).all()
        avg_rating = sum(r[0] for r in ratings) / total_feedback
        
        # Rating distribution
        rating_distribution = {}
        for i in range(1, 6):
            count = db.query(Feedback).filter(Feedback.rating == i).count()
            rating_distribution[f"{i}_star"] = count
        
        # Feedback type distribution
        feedback_types = db.query(Feedback.feedback_type).all()
        type_distribution = {}
        for f_type in set(f[0] for f in feedback_types):
            count = db.query(Feedback).filter(Feedback.feedback_type == f_type).count()
            type_distribution[f_type] = count
        
        return {
            "total_feedback": total_feedback,
            "average_rating": round(avg_rating, 2),
            "rating_distribution": rating_distribution,
            "feedback_type_distribution": type_distribution
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error retrieving feedback statistics: {str(e)}"
        ) 