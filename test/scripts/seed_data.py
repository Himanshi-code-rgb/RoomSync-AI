#!/usr/bin/env python3
"""
Database seeding script for the Roommate Matching System.
This script populates the database with sample users, rooms, and matches for testing.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.database import SessionLocal, engine
from backend.models import User, Room, Match, Feedback
from backend.models.user import SleepTime, SocialLevel, WorkHours, Cleanliness, Pets
from backend.services.matching_service import MatchingService
from backend.services.voice_service import VoiceService
import json
from datetime import datetime, timedelta

def seed_users(db):
    """Seed the database with sample users"""
    print("Seeding users...")
    
    users_data = [
        {
            "name": "Sarah Johnson",
            "email": "sarah.johnson@email.com",
            "phone": "+1-555-0101",
            "sleep_time": SleepTime.EARLY,
            "social_level": SocialLevel.EXTROVERT,
            "work_hours": WorkHours.NINE_TO_FIVE,
            "cleanliness": Cleanliness.HIGH,
            "pets": Pets.NO,
            "budget_min": 800,
            "budget_max": 1200,
            "move_in_date": datetime.now() + timedelta(days=30),
            "lease_duration": 12,
            "room_type_preference": "twin",
            "floor_preference": "upper",
            "window_preference": "yes",
            "voice_conversation_id": "conv_sarah_001"
        },
        {
            "name": "Emily Chen",
            "email": "emily.chen@email.com",
            "phone": "+1-555-0102",
            "sleep_time": SleepTime.LATE,
            "social_level": SocialLevel.INTROVERT,
            "work_hours": WorkHours.SHIFT,
            "cleanliness": Cleanliness.MEDIUM,
            "pets": Pets.YES,
            "budget_min": 600,
            "budget_max": 1000,
            "move_in_date": datetime.now() + timedelta(days=45),
            "lease_duration": 6,
            "room_type_preference": "single",
            "floor_preference": "ground",
            "window_preference": "any",
            "voice_conversation_id": "conv_emily_002"
        },
        {
            "name": "Maria Rodriguez",
            "email": "maria.rodriguez@email.com",
            "phone": "+1-555-0103",
            "sleep_time": SleepTime.EARLY,
            "social_level": SocialLevel.EXTROVERT,
            "work_hours": WorkHours.NINE_TO_FIVE,
            "cleanliness": Cleanliness.HIGH,
            "pets": Pets.NO,
            "budget_min": 900,
            "budget_max": 1300,
            "move_in_date": datetime.now() + timedelta(days=15),
            "lease_duration": 12,
            "room_type_preference": "twin",
            "floor_preference": "any",
            "window_preference": "yes",
            "voice_conversation_id": "conv_maria_003"
        },
        {
            "name": "Jessica Kim",
            "email": "jessica.kim@email.com",
            "phone": "+1-555-0104",
            "sleep_time": SleepTime.LATE,
            "social_level": SocialLevel.INTROVERT,
            "work_hours": WorkHours.SHIFT,
            "cleanliness": Cleanliness.LOW,
            "pets": Pets.YES,
            "budget_min": 500,
            "budget_max": 800,
            "move_in_date": datetime.now() + timedelta(days=60),
            "lease_duration": 3,
            "room_type_preference": "single",
            "floor_preference": "any",
            "window_preference": "no",
            "voice_conversation_id": "conv_jessica_004"
        },
        {
            "name": "Amanda Wilson",
            "email": "amanda.wilson@email.com",
            "phone": "+1-555-0105",
            "sleep_time": SleepTime.EARLY,
            "social_level": SocialLevel.EXTROVERT,
            "work_hours": WorkHours.NINE_TO_FIVE,
            "cleanliness": Cleanliness.MEDIUM,
            "pets": Pets.NO,
            "budget_min": 700,
            "budget_max": 1100,
            "move_in_date": datetime.now() + timedelta(days=20),
            "lease_duration": 12,
            "room_type_preference": "twin",
            "floor_preference": "upper",
            "window_preference": "yes",
            "voice_conversation_id": "conv_amanda_005"
        }
    ]
    
    users = []
    for user_data in users_data:
        user = User(**user_data)
        db.add(user)
        users.append(user)
    
    db.commit()
    print(f"Created {len(users)} users")
    return users

def seed_rooms(db):
    """Seed the database with sample rooms"""
    print("Seeding rooms...")
    
    rooms_data = [
        {
            "room_number": "101",
            "room_type": "twin",
            "capacity": 2,
            "current_occupancy": 0,
            "floor": 1,
            "has_window": True,
            "is_available": True,
            "preferred_sleep_time": "early",
            "preferred_social_level": "extrovert",
            "preferred_work_hours": "9-5",
            "preferred_cleanliness": "high",
            "pets_allowed": False,
            "monthly_rent": 1000,
            "description": "Spacious twin room with large windows and city view",
            "amenities": json.dumps(["WiFi", "AC", "Private Bathroom", "Balcony"])
        },
        {
            "room_number": "102",
            "room_type": "twin",
            "capacity": 2,
            "current_occupancy": 0,
            "floor": 1,
            "has_window": True,
            "is_available": True,
            "preferred_sleep_time": "any",
            "preferred_social_level": "any",
            "preferred_work_hours": "any",
            "preferred_cleanliness": "medium",
            "pets_allowed": True,
            "monthly_rent": 950,
            "description": "Comfortable twin room with garden view",
            "amenities": json.dumps(["WiFi", "AC", "Shared Bathroom", "Garden Access"])
        },
        {
            "room_number": "201",
            "room_type": "single",
            "capacity": 1,
            "current_occupancy": 0,
            "floor": 2,
            "has_window": True,
            "is_available": True,
            "preferred_sleep_time": "any",
            "preferred_social_level": "any",
            "preferred_work_hours": "any",
            "preferred_cleanliness": "medium",
            "pets_allowed": True,
            "monthly_rent": 800,
            "description": "Cozy single room with city view",
            "amenities": json.dumps(["WiFi", "AC", "Shared Bathroom"])
        },
        {
            "room_number": "202",
            "room_type": "single",
            "capacity": 1,
            "current_occupancy": 0,
            "floor": 2,
            "has_window": False,
            "is_available": True,
            "preferred_sleep_time": "late",
            "preferred_social_level": "introvert",
            "preferred_work_hours": "shift",
            "preferred_cleanliness": "low",
            "pets_allowed": True,
            "monthly_rent": 700,
            "description": "Quiet single room without windows",
            "amenities": json.dumps(["WiFi", "AC", "Shared Bathroom"])
        },
        {
            "room_number": "301",
            "room_type": "twin",
            "capacity": 2,
            "current_occupancy": 0,
            "floor": 3,
            "has_window": True,
            "is_available": True,
            "preferred_sleep_time": "early",
            "preferred_social_level": "extrovert",
            "preferred_work_hours": "9-5",
            "preferred_cleanliness": "high",
            "pets_allowed": False,
            "monthly_rent": 1100,
            "description": "Premium twin room with panoramic view",
            "amenities": json.dumps(["WiFi", "AC", "Private Bathroom", "Balcony", "Premium View"])
        }
    ]
    
    rooms = []
    for room_data in rooms_data:
        room = Room(**room_data)
        db.add(room)
        rooms.append(room)
    
    db.commit()
    print(f"Created {len(rooms)} rooms")
    return rooms

def seed_matches(db, users):
    """Seed the database with sample matches"""
    print("Seeding matches...")
    
    # Use matching service to generate realistic matches
    matching_service = MatchingService()
    
    matches = []
    for i, user in enumerate(users):
        # Find matches for each user
        user_matches = matching_service.find_matches(db, user.id, limit=3)
        
        for match_data in user_matches:
            # Create match record
            match = Match(
                user_id=user.id,
                matched_user_id=match_data['matched_user']['id'],
                room_id=match_data['suggested_room']['id'] if match_data['suggested_room'] else None,
                compatibility_score=match_data['compatibility_score'],
                sleep_compatibility=match_data['individual_scores']['sleep_compatibility'],
                social_compatibility=match_data['individual_scores']['social_compatibility'],
                work_compatibility=match_data['individual_scores']['work_compatibility'],
                cleanliness_compatibility=match_data['individual_scores']['cleanliness_compatibility'],
                pets_compatibility=match_data['individual_scores']['pets_compatibility'],
                match_reason=match_data['match_reason'],
                match_status="pending"
            )
            db.add(match)
            matches.append(match)
    
    db.commit()
    print(f"Created {len(matches)} matches")
    return matches

def seed_feedback(db, matches):
    """Seed the database with sample feedback"""
    print("Seeding feedback...")
    
    feedback_data = [
        {"rating": 4.5, "comments": "Great match! We get along really well and have similar schedules.", "feedback_type": "general"},
        {"rating": 3.5, "comments": "Good match overall, but we have different cleanliness standards.", "feedback_type": "roommate"},
        {"rating": 5.0, "comments": "Perfect match! We're like long-lost sisters.", "feedback_type": "general"},
        {"rating": 4.0, "comments": "Good roommate, the room is perfect for both of us.", "feedback_type": "room"},
        {"rating": 2.5, "comments": "Not the best match. We have very different lifestyles.", "feedback_type": "roommate"}
    ]
    
    feedbacks = []
    for i, match in enumerate(matches[:5]):  # Add feedback for first 5 matches
        feedback = Feedback(
            user_id=match.user_id,
            match_id=match.id,
            rating=feedback_data[i % len(feedback_data)]["rating"],
            comments=feedback_data[i % len(feedback_data)]["comments"],
            feedback_type=feedback_data[i % len(feedback_data)]["feedback_type"]
        )
        db.add(feedback)
        feedbacks.append(feedback)
    
    db.commit()
    print(f"Created {len(feedbacks)} feedback entries")
    return feedbacks

def simulate_voice_conversations(db, users):
    """Simulate voice conversations for users"""
    print("Simulating voice conversations...")
    
    voice_service = VoiceService()
    
    # Simulate conversations for each user
    for user in users:
        # Start conversation
        conversation = voice_service.start_conversation()
        
        # Simulate responses based on user preferences
        responses = [
            user.sleep_time.value,
            user.social_level.value,
            user.work_hours.value,
            user.cleanliness.value,
            user.pets.value
        ]
        
        # Process responses
        result = voice_service.simulate_voice_input(conversation["conversation_id"], responses)
        
        # Update user with voice conversation data
        user.voice_conversation_id = conversation["conversation_id"]
        user.voice_data = json.dumps(result)
    
    db.commit()
    print(f"Simulated voice conversations for {len(users)} users")

def main():
    """Main seeding function"""
    print("Starting database seeding...")
    
    db = SessionLocal()
    
    try:
        # Clear existing data
        print("Clearing existing data...")
        db.query(Feedback).delete()
        db.query(Match).delete()
        db.query(Room).delete()
        db.query(User).delete()
        db.commit()
        
        # Seed data
        users = seed_users(db)
        rooms = seed_rooms(db)
        matches = seed_matches(db, users)
        feedbacks = seed_feedback(db, matches)
        simulate_voice_conversations(db, users)
        
        print("\nDatabase seeding completed successfully!")
        print(f"Summary:")
        print(f"- Users: {len(users)}")
        print(f"- Rooms: {len(rooms)}")
        print(f"- Matches: {len(matches)}")
        print(f"- Feedback: {len(feedbacks)}")
        
    except Exception as e:
        print(f"Error during seeding: {e}")
        db.rollback()
        raise
    finally:
        db.close()

if __name__ == "__main__":
    main() 