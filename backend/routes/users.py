from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db
from ..models.user import User
from ..schemas.user import UserCreate, UserResponse, UserUpdate
from ..services.matching_service import MatchingService

router = APIRouter(prefix="/users", tags=["users"])

@router.post("/submit-profile", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def submit_profile(user_data: UserCreate, db: Session = Depends(get_db)):
    """
    Submit a new user profile for roommate matching.
    
    This endpoint accepts structured JSON input with user preferences and stores
    the profile in the database for matching purposes.
    """
    try:
        # Check if user already exists
        existing_user = db.query(User).filter(User.email == user_data.email).first()
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="User with this email already exists"
            )
        
        # Create new user with default password hash for profile creation
        user_dict = user_data.dict()
        user_dict['password_hash'] = "profile_only_no_auth"  # Default hash for profile-only users
        
        # Convert enum objects to strings if needed
        if user_dict.get('sleep_time') and hasattr(user_dict['sleep_time'], 'value'):
            user_dict['sleep_time'] = user_dict['sleep_time'].value
        if user_dict.get('social_level') and hasattr(user_dict['social_level'], 'value'):
            user_dict['social_level'] = user_dict['social_level'].value
        if user_dict.get('work_hours') and hasattr(user_dict['work_hours'], 'value'):
            user_dict['work_hours'] = user_dict['work_hours'].value
        if user_dict.get('cleanliness') and hasattr(user_dict['cleanliness'], 'value'):
            user_dict['cleanliness'] = user_dict['cleanliness'].value
        if user_dict.get('pets') and hasattr(user_dict['pets'], 'value'):
            user_dict['pets'] = user_dict['pets'].value
        
        user = User(**user_dict)
        db.add(user)
        db.commit()
        db.refresh(user)
        
        return user
        
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error creating user profile: {str(e)}"
        )

@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    """Get user profile by ID"""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return user

@router.put("/{user_id}", response_model=UserResponse)
def update_user(user_id: int, user_data: UserUpdate, db: Session = Depends(get_db)):
    """Update user profile"""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    # Update only provided fields
    update_data = user_data.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(user, field, value)
    
    db.commit()
    db.refresh(user)
    return user

@router.get("/", response_model=List[UserResponse])
def get_all_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get all users with pagination"""
    users = db.query(User).offset(skip).limit(limit).all()
    return users

@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int, db: Session = Depends(get_db)):
    """Delete user profile"""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    db.delete(user)
    db.commit()
    return None 