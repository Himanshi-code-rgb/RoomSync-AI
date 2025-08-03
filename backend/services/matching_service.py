import numpy as np
import pandas as pd
from sklearn.neighbors import NearestNeighbors
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sqlalchemy.orm import Session
from typing import List, Dict, Tuple, Optional
import json
from ..models.user import User, SleepTime, SocialLevel, WorkHours, Cleanliness, Pets
from ..models.match import Match
from ..models.room import Room

class MatchingService:
    def __init__(self):
        self.label_encoders = {}
        self.scaler = StandardScaler()
        self.model = None
        self.is_trained = False
        
    def _encode_categorical_features(self, users_data: List[Dict]) -> np.ndarray:
        """Encode categorical features for ML model"""
        if not users_data:
            return np.array([])
            
        # Convert to DataFrame
        df = pd.DataFrame(users_data)
        
        # Define categorical columns
        categorical_cols = ['sleep_time', 'social_level', 'work_hours', 'cleanliness', 'pets']
        
        # Encode categorical features
        encoded_data = []
        for col in categorical_cols:
            if col in df.columns:
                if col not in self.label_encoders:
                    self.label_encoders[col] = LabelEncoder()
                    # Fit on data including 'unknown' values
                    self.label_encoders[col].fit(df[col].fillna('unknown'))
                
                encoded_col = self.label_encoders[col].transform(df[col].fillna('unknown'))
                encoded_data.append(encoded_col)
        
        # Combine encoded features
        if encoded_data:
            return np.column_stack(encoded_data)
        return np.array([])
    
    def _prepare_features(self, user: User) -> np.ndarray:
        """Prepare features for a single user"""
        # Check if user has complete preference data
        if not (user.sleep_time and user.social_level and user.work_hours and 
                user.cleanliness and user.pets):
            return np.array([])  # Return empty array for incomplete data
        
        user_data = {
            'sleep_time': user.sleep_time,
            'social_level': user.social_level,
            'work_hours': user.work_hours,
            'cleanliness': user.cleanliness,
            'pets': user.pets
        }
        
        # Encode the single user
        encoded = self._encode_categorical_features([user_data])
        return encoded[0] if len(encoded) > 0 else np.array([])
    
    def train_model(self, db: Session) -> bool:
        """Train the KNN model on existing user data"""
        try:
            # Get all users
            users = db.query(User).all()
            if len(users) < 2:
                return False
            
            # Prepare training data - only include users with complete preference data
            users_data = []
            for user in users:
                # Skip users with null values for any preference field
                if (user.sleep_time and user.social_level and user.work_hours and 
                    user.cleanliness and user.pets):
                    users_data.append({
                        'sleep_time': user.sleep_time,
                        'social_level': user.social_level,
                        'work_hours': user.work_hours,
                        'cleanliness': user.cleanliness,
                        'pets': user.pets
                    })
            
            # Encode features
            X = self._encode_categorical_features(users_data)
            if len(X) == 0:
                return False
            
            # Scale features
            X_scaled = self.scaler.fit_transform(X)
            
            # Train KNN model
            self.model = NearestNeighbors(n_neighbors=min(5, len(users)), algorithm='auto')
            self.model.fit(X_scaled)
            self.is_trained = True
            
            return True
            
        except Exception as e:
            print(f"Error training model: {e}")
            return False
    
    def calculate_compatibility_score(self, user1: User, user2: User) -> Tuple[float, Dict[str, float], str]:
        """Calculate compatibility score between two users"""
        # Individual compatibility scores
        sleep_score = self._calculate_sleep_compatibility(user1, user2)
        social_score = self._calculate_social_compatibility(user1, user2)
        work_score = self._calculate_work_compatibility(user1, user2)
        cleanliness_score = self._calculate_cleanliness_compatibility(user1, user2)
        pets_score = self._calculate_pets_compatibility(user1, user2)
        
        # Weighted average
        weights = {
            'sleep': 0.25,
            'social': 0.20,
            'work': 0.20,
            'cleanliness': 0.25,
            'pets': 0.10
        }
        
        overall_score = (
            sleep_score * weights['sleep'] +
            social_score * weights['social'] +
            work_score * weights['work'] +
            cleanliness_score * weights['cleanliness'] +
            pets_score * weights['pets']
        )
        
        # Generate match reason
        match_reason = self._generate_match_reason(
            sleep_score, social_score, work_score, cleanliness_score, pets_score
        )
        
        return overall_score, {
            'sleep_compatibility': sleep_score,
            'social_compatibility': social_score,
            'work_compatibility': work_score,
            'cleanliness_compatibility': cleanliness_score,
            'pets_compatibility': pets_score
        }, match_reason
    
    def _calculate_sleep_compatibility(self, user1: User, user2: User) -> float:
        """Calculate sleep schedule compatibility"""
        if user1.sleep_time == user2.sleep_time:
            return 1.0
        return 0.3  # Some compatibility for different sleep schedules
    
    def _calculate_social_compatibility(self, user1: User, user2: User) -> float:
        """Calculate social level compatibility"""
        if user1.social_level == user2.social_level:
            return 1.0
        elif (user1.social_level == 'introvert' and user2.social_level == 'extrovert') or \
             (user1.social_level == 'extrovert' and user2.social_level == 'introvert'):
            return 0.7  # Introvert-Extrovert pairs can work well
        return 0.5
    
    def _calculate_work_compatibility(self, user1: User, user2: User) -> float:
        """Calculate work schedule compatibility"""
        if user1.work_hours == user2.work_hours:
            return 1.0
        return 0.6  # Different work schedules can still be compatible
    
    def _calculate_cleanliness_compatibility(self, user1: User, user2: User) -> float:
        """Calculate cleanliness compatibility"""
        if user1.cleanliness == user2.cleanliness:
            return 1.0
        elif (user1.cleanliness == 'medium' and user2.cleanliness in ['low', 'high']) or \
             (user2.cleanliness == 'medium' and user1.cleanliness in ['low', 'high']):
            return 0.8  # Medium can work with both
        elif (user1.cleanliness == 'low' and user2.cleanliness == 'high') or \
             (user1.cleanliness == 'high' and user2.cleanliness == 'low'):
            return 0.2  # Low-High mismatch
        return 0.5
    
    def _calculate_pets_compatibility(self, user1: User, user2: User) -> float:
        """Calculate pets compatibility"""
        if user1.pets == user2.pets:
            return 1.0
        return 0.0  # No compatibility if one wants pets and other doesn't
    
    def _generate_match_reason(self, sleep_score: float, social_score: float, 
                              work_score: float, cleanliness_score: float, pets_score: float) -> str:
        """Generate human-readable match reason"""
        reasons = []
        
        if sleep_score >= 0.8:
            reasons.append("similar sleep schedules")
        if social_score >= 0.8:
            reasons.append("compatible social preferences")
        if work_score >= 0.8:
            reasons.append("similar work schedules")
        if cleanliness_score >= 0.8:
            reasons.append("matching cleanliness standards")
        if pets_score >= 0.8:
            reasons.append("compatible pet preferences")
        
        if not reasons:
            reasons.append("moderate compatibility across preferences")
        
        return f"Good match due to {', '.join(reasons)}"
    
    def find_matches(self, db: Session, user_id: int, limit: int = 5) -> List[Dict]:
        """Find best matches for a user"""
        try:
            # Get the target user
            target_user = db.query(User).filter(User.id == user_id).first()
            if not target_user:
                return []
            
            # Get all other users
            other_users = db.query(User).filter(User.id != user_id).all()
            if not other_users:
                return []
            
            # Calculate compatibility with all other users
            matches = []
            for other_user in other_users:
                score, individual_scores, reason = self.calculate_compatibility_score(target_user, other_user)
                
                # Find best available room for this match
                best_room = self._find_best_room(db, target_user, other_user)
                
                matches.append({
                    'matched_user': other_user.to_dict(),
                    'compatibility_score': round(score * 100, 2),
                    'individual_scores': individual_scores,
                    'match_reason': reason,
                    'suggested_room': best_room.to_dict() if best_room else None
                })
            
            # Sort by compatibility score and return top matches
            matches.sort(key=lambda x: x['compatibility_score'], reverse=True)
            return matches[:limit]
            
        except Exception as e:
            print(f"Error finding matches: {e}")
            return []
    
    def _find_best_room(self, db: Session, user1: User, user2: User) -> Optional[Room]:
        """Find the best available room for a pair of users"""
        try:
            # Get available rooms
            available_rooms = db.query(Room).filter(Room.is_available == True).all()
            
            best_room = None
            best_score = 0
            
            for room in available_rooms:
                # Check if room can accommodate both users
                if room.capacity < 2:
                    continue
                
                # Calculate room compatibility score
                room_score = self._calculate_room_compatibility(room, user1, user2)
                
                if room_score > best_score:
                    best_score = room_score
                    best_room = room
            
            return best_room
            
        except Exception as e:
            print(f"Error finding best room: {e}")
            return None
    
    def _calculate_room_compatibility(self, room: Room, user1: User, user2: User) -> float:
        """Calculate how well a room fits the users' preferences"""
        score = 0.0
        
        # Check room type preference
        if user1.room_type_preference and user1.room_type_preference == room.room_type:
            score += 0.3
        if user2.room_type_preference and user2.room_type_preference == room.room_type:
            score += 0.3
        
        # Check floor preference
        if user1.floor_preference:
            if user1.floor_preference == "ground" and room.floor == 1:
                score += 0.2
            elif user1.floor_preference == "upper" and room.floor > 1:
                score += 0.2
        if user2.floor_preference:
            if user2.floor_preference == "ground" and room.floor == 1:
                score += 0.2
            elif user2.floor_preference == "upper" and room.floor > 1:
                score += 0.2
        
        # Check window preference
        if user1.window_preference:
            if user1.window_preference == "yes" and room.has_window:
                score += 0.1
            elif user1.window_preference == "no" and not room.has_window:
                score += 0.1
        if user2.window_preference:
            if user2.window_preference == "yes" and room.has_window:
                score += 0.1
            elif user2.window_preference == "no" and not room.has_window:
                score += 0.1
        
        return score 