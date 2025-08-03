#!/usr/bin/env python3
"""
Seed dummy data for roommate matching system with Indian names
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.database import engine, SessionLocal
from backend.models.user import User
from datetime import datetime
import json

def seed_dummy_data():
    """Seed the database with dummy users for testing roommate matching"""
    
    # Sample users with Indian names and varied preferences
    dummy_users = [
        {
            "name": "Priya Sharma",
            "email": "priya.sharma@example.com",
            "password_hash": "profile_only_no_auth",
            "phone": "+91-98765-43210",
            "sleep_time": "early",
            "social_level": "introvert",
            "work_hours": "9-5",
            "cleanliness": "high",
            "pets": "no",
            "budget_min": 15000,
            "budget_max": 25000,
            "move_in_date": datetime(2024, 9, 1),
            "lease_duration": 12,
            "room_type_preference": "single",
            "floor_preference": "upper",
            "window_preference": "yes",
            "voice_data": json.dumps({
                "answers": ["I prefer early mornings and quiet environments"],
                "current_answer": "I'm a morning person who likes clean spaces"
            })
        },
        {
            "name": "Aisha Patel",
            "email": "aisha.patel@example.com",
            "password_hash": "profile_only_no_auth",
            "phone": "+91-98765-43211",
            "sleep_time": "late",
            "social_level": "extrovert",
            "work_hours": "shift",
            "cleanliness": "medium",
            "pets": "yes",
            "budget_min": 12000,
            "budget_max": 20000,
            "move_in_date": datetime(2024, 8, 15),
            "lease_duration": 6,
            "room_type_preference": "twin",
            "floor_preference": "any",
            "window_preference": "any",
            "voice_data": json.dumps({
                "answers": ["I work night shifts and love having friends over"],
                "current_answer": "I'm a night owl who enjoys socializing"
            })
        },
        {
            "name": "Zara Khan",
            "email": "zara.khan@example.com",
            "password_hash": "profile_only_no_auth",
            "phone": "+91-98765-43212",
            "sleep_time": "early",
            "social_level": "extrovert",
            "work_hours": "9-5",
            "cleanliness": "high",
            "pets": "no",
            "budget_min": 18000,
            "budget_max": 30000,
            "move_in_date": datetime(2024, 9, 1),
            "lease_duration": 12,
            "room_type_preference": "single",
            "floor_preference": "ground",
            "window_preference": "yes",
            "voice_data": json.dumps({
                "answers": ["I'm an early bird who loves hosting gatherings"],
                "current_answer": "I wake up early and enjoy social activities"
            })
        },
        {
            "name": "Meera Reddy",
            "email": "meera.reddy@example.com",
            "password_hash": "profile_only_no_auth",
            "phone": "+91-98765-43213",
            "sleep_time": "late",
            "social_level": "introvert",
            "work_hours": "shift",
            "cleanliness": "low",
            "pets": "no",
            "budget_min": 10000,
            "budget_max": 18000,
            "move_in_date": datetime(2024, 8, 20),
            "lease_duration": 6,
            "room_type_preference": "twin",
            "floor_preference": "upper",
            "window_preference": "no",
            "voice_data": json.dumps({
                "answers": ["I work irregular hours and prefer minimal social interaction"],
                "current_answer": "I'm a night worker who likes quiet spaces"
            })
        },
        {
            "name": "Ananya Singh",
            "email": "ananya.singh@example.com",
            "password_hash": "profile_only_no_auth",
            "phone": "+91-98765-43214",
            "sleep_time": "early",
            "social_level": "introvert",
            "work_hours": "9-5",
            "cleanliness": "medium",
            "pets": "yes",
            "budget_min": 14000,
            "budget_max": 22000,
            "move_in_date": datetime(2024, 9, 1),
            "lease_duration": 12,
            "room_type_preference": "single",
            "floor_preference": "any",
            "window_preference": "yes",
            "voice_data": json.dumps({
                "answers": ["I'm a morning person but prefer quiet living"],
                "current_answer": "I wake up early but enjoy peaceful environments"
            })
        },
        {
            "name": "Fatima Ali",
            "email": "fatima.ali@example.com",
            "password_hash": "profile_only_no_auth",
            "phone": "+91-98765-43215",
            "sleep_time": "late",
            "social_level": "extrovert",
            "work_hours": "shift",
            "cleanliness": "high",
            "pets": "no",
            "budget_min": 16000,
            "budget_max": 28000,
            "move_in_date": datetime(2024, 8, 25),
            "lease_duration": 12,
            "room_type_preference": "twin",
            "floor_preference": "ground",
            "window_preference": "any",
            "voice_data": json.dumps({
                "answers": ["I work late but love having friends over and keeping clean"],
                "current_answer": "I'm a night worker who enjoys socializing and cleanliness"
            })
        },
        {
            "name": "Kavya Iyer",
            "email": "kavya.iyer@example.com",
            "password_hash": "profile_only_no_auth",
            "phone": "+91-98765-43216",
            "sleep_time": "early",
            "social_level": "extrovert",
            "work_hours": "9-5",
            "cleanliness": "low",
            "pets": "yes",
            "budget_min": 11000,
            "budget_max": 19000,
            "move_in_date": datetime(2024, 9, 1),
            "lease_duration": 6,
            "room_type_preference": "twin",
            "floor_preference": "any",
            "window_preference": "no",
            "voice_data": json.dumps({
                "answers": ["I'm an early riser who loves socializing but is relaxed about cleaning"],
                "current_answer": "I wake up early, love people, but don't stress about tidiness"
            })
        },
        {
            "name": "Riya Gupta",
            "email": "riya.gupta@example.com",
            "password_hash": "profile_only_no_auth",
            "phone": "+91-98765-43217",
            "sleep_time": "late",
            "social_level": "introvert",
            "work_hours": "9-5",
            "cleanliness": "high",
            "pets": "no",
            "budget_min": 17000,
            "budget_max": 26000,
            "move_in_date": datetime(2024, 8, 30),
            "lease_duration": 12,
            "room_type_preference": "single",
            "floor_preference": "upper",
            "window_preference": "yes",
            "voice_data": json.dumps({
                "answers": ["I stay up late but prefer quiet and clean environments"],
                "current_answer": "I'm a night owl who values peace and cleanliness"
            })
        },
        {
            "name": "Sana Sheikh",
            "email": "sana.sheikh@example.com",
            "password_hash": "profile_only_no_auth",
            "phone": "+91-98765-43218",
            "sleep_time": "early",
            "social_level": "extrovert",
            "work_hours": "shift",
            "cleanliness": "medium",
            "pets": "yes",
            "budget_min": 13000,
            "budget_max": 21000,
            "move_in_date": datetime(2024, 9, 1),
            "lease_duration": 6,
            "room_type_preference": "twin",
            "floor_preference": "ground",
            "window_preference": "any",
            "voice_data": json.dumps({
                "answers": ["I wake up early, work shifts, and love socializing"],
                "current_answer": "I'm an early bird with shift work who enjoys company"
            })
        },
        {
            "name": "Diya Verma",
            "email": "diya.verma@example.com",
            "password_hash": "profile_only_no_auth",
            "phone": "+91-98765-43219",
            "sleep_time": "late",
            "social_level": "introvert",
            "work_hours": "9-5",
            "cleanliness": "low",
            "pets": "no",
            "budget_min": 9000,
            "budget_max": 16000,
            "move_in_date": datetime(2024, 8, 20),
            "lease_duration": 12,
            "room_type_preference": "twin",
            "floor_preference": "upper",
            "window_preference": "no",
            "voice_data": json.dumps({
                "answers": ["I stay up late, prefer quiet, and don't mind mess"],
                "current_answer": "I'm a night person who likes solitude and relaxed living"
            })
        }
    ]
    
    db = SessionLocal()
    try:
        # Check if users already exist
        existing_users = db.query(User).count()
        if existing_users > 0:
            print(f"⚠️  Database already has {existing_users} users.")
            print("   Adding dummy data anyway for testing...")
        
        # Create users
        for user_data in dummy_users:
            user = User(**user_data)
            db.add(user)
        
        db.commit()
        print(f"✅ Successfully added {len(dummy_users)} dummy users with Indian names!")
        print("\n📋 Added Users:")
        for user in dummy_users:
            print(f"   • {user['name']} - {user['sleep_time']} sleeper, {user['social_level']}, {user['cleanliness']} cleanliness")
        
        print(f"\n🎯 Now you can test roommate matching with these profiles!")
        print(f"   Total users in database: {db.query(User).count()}")
        
    except Exception as e:
        db.rollback()
        print(f"❌ Error seeding data: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    print("🌱 Seeding dummy data for roommate matching system...")
    print("=" * 60)
    seed_dummy_data()
    print("=" * 60)
    print("✨ Done!") 