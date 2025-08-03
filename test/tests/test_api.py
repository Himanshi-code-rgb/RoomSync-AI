import pytest
import httpx
import json
from fastapi.testclient import TestClient
from backend.main import app
from backend.database import get_db, SessionLocal
from backend.models import User, Room, Match, Feedback
from backend.models.user import SleepTime, SocialLevel, WorkHours, Cleanliness, Pets

client = TestClient(app)

# Test data
sample_users = [
    {
        "name": "Sarah Johnson",
        "email": "sarah.johnson@email.com",
        "phone": "+1-555-0101",
        "sleep_time": "early",
        "social_level": "extrovert",
        "work_hours": "9-5",
        "cleanliness": "high",
        "pets": "no",
        "budget_min": 800,
        "budget_max": 1200,
        "room_type_preference": "twin",
        "floor_preference": "upper",
        "window_preference": "yes"
    },
    {
        "name": "Emily Chen",
        "email": "emily.chen@email.com",
        "phone": "+1-555-0102",
        "sleep_time": "late",
        "social_level": "introvert",
        "work_hours": "shift",
        "cleanliness": "medium",
        "pets": "yes",
        "budget_min": 600,
        "budget_max": 1000,
        "room_type_preference": "single",
        "floor_preference": "ground",
        "window_preference": "any"
    },
    {
        "name": "Maria Rodriguez",
        "email": "maria.rodriguez@email.com",
        "phone": "+1-555-0103",
        "sleep_time": "early",
        "social_level": "extrovert",
        "work_hours": "9-5",
        "cleanliness": "high",
        "pets": "no",
        "budget_min": 900,
        "budget_max": 1300,
        "room_type_preference": "twin",
        "floor_preference": "any",
        "window_preference": "yes"
    }
]

sample_rooms = [
    {
        "room_number": "101",
        "room_type": "twin",
        "capacity": 2,
        "floor": 1,
        "has_window": True,
        "is_available": True,
        "preferred_sleep_time": "early",
        "preferred_social_level": "extrovert",
        "preferred_work_hours": "9-5",
        "preferred_cleanliness": "high",
        "pets_allowed": False,
        "monthly_rent": 1000,
        "description": "Spacious twin room with large windows",
        "amenities": '["WiFi", "AC", "Private Bathroom"]'
    },
    {
        "room_number": "202",
        "room_type": "single",
        "capacity": 1,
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
        "amenities": '["WiFi", "AC", "Shared Bathroom"]'
    },
    {
        "room_number": "301",
        "room_type": "twin",
        "capacity": 2,
        "floor": 3,
        "has_window": False,
        "is_available": True,
        "preferred_sleep_time": "late",
        "preferred_social_level": "introvert",
        "preferred_work_hours": "shift",
        "preferred_cleanliness": "low",
        "pets_allowed": True,
        "monthly_rent": 900,
        "description": "Quiet twin room without windows",
        "amenities": '["WiFi", "AC", "Private Bathroom"]'
    }
]

def test_root_endpoint():
    """Test the root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert "endpoints" in data

def test_health_check():
    """Test the health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"

def test_database_status():
    """Test the database status endpoint"""
    response = client.get("/database-status")
    assert response.status_code == 200
    data = response.json()
    assert "status" in data

def test_submit_profile():
    """Test profile submission"""
    user_data = sample_users[0]
    response = client.post("/users/submit-profile", json=user_data)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == user_data["name"]
    assert data["email"] == user_data["email"]
    return data["id"]

def test_get_user():
    """Test getting a user profile"""
    # First create a user
    user_id = test_submit_profile()
    
    # Then get the user
    response = client.get(f"/users/{user_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == user_id

def test_create_room():
    """Test room creation"""
    room_data = sample_rooms[0]
    response = client.post("/rooms/", json=room_data)
    assert response.status_code == 201
    data = response.json()
    assert data["room_number"] == room_data["room_number"]
    return data["id"]

def test_get_available_rooms():
    """Test getting available rooms"""
    # First create a room
    room_id = test_create_room()
    
    # Then get available rooms
    response = client.get("/rooms/available")
    assert response.status_code == 200
    data = response.json()
    assert len(data) > 0

def test_voice_conversation():
    """Test voice conversation simulation"""
    # Start conversation
    response = client.post("/voice/start-conversation")
    assert response.status_code == 200
    data = response.json()
    conversation_id = data["conversation_id"]
    
    # Simulate responses
    responses = ["early", "extrovert", "9-5", "high", "no"]
    response = client.post("/voice/simulate-conversation", json=responses)
    assert response.status_code == 200
    data = response.json()
    assert data["simulation_result"]["is_complete"] == True

def test_match_result():
    """Test getting match results"""
    # First create users
    user1_id = test_submit_profile()
    
    # Create second user
    user2_data = sample_users[1]
    response = client.post("/users/submit-profile", json=user2_data)
    user2_id = response.json()["id"]
    
    # Get match results
    response = client.get(f"/matches/match-result/{user1_id}")
    assert response.status_code == 200
    data = response.json()
    # Should have at least one match
    assert len(data) > 0

def test_admin_logs():
    """Test admin logs endpoint"""
    # Use the default admin API key
    headers = {"X-API-Key": "admin-secret-key-2024"}
    response = client.get("/admin/logs", headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert "summary" in data
    assert "users" in data
    assert "rooms" in data
    assert "matches" in data

def test_feedback():
    """Test feedback submission"""
    # First create a match
    user1_id = test_submit_profile()
    user2_data = sample_users[1]
    response = client.post("/users/submit-profile", json=user2_data)
    user2_id = response.json()["id"]
    
    # Get matches to find a match ID
    response = client.get(f"/matches/match-result/{user1_id}")
    matches = response.json()
    
    if matches:
        match_id = matches[0].get("id", 1)  # Use first match or default to 1
        
        # Submit feedback
        feedback_data = {
            "user_id": user1_id,
            "match_id": match_id,
            "rating": 4.5,
            "comments": "Great match! We get along really well.",
            "feedback_type": "general"
        }
        response = client.post("/feedback/", json=feedback_data)
        assert response.status_code == 201
        data = response.json()
        assert data["rating"] == 4.5

def test_compatible_rooms():
    """Test finding compatible rooms for a user"""
    # First create a user
    user_id = test_submit_profile()
    
    # Create a room
    test_create_room()
    
    # Find compatible rooms
    response = client.get(f"/rooms/compatible/{user_id}")
    assert response.status_code == 200
    data = response.json()
    # Should return a list of compatible rooms

def test_room_assignment():
    """Test room assignment"""
    # Create user and room
    user_id = test_submit_profile()
    room_id = test_create_room()
    
    # Assign user to room
    response = client.post(f"/rooms/assign/{user_id}/{room_id}")
    assert response.status_code == 200
    data = response.json()
    assert "successfully assigned" in data["message"]

def test_system_statistics():
    """Test system statistics endpoint"""
    headers = {"X-API-Key": "admin-secret-key-2024"}
    response = client.get("/admin/statistics", headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert "user_statistics" in data
    assert "room_statistics" in data
    assert "match_statistics" in data

if __name__ == "__main__":
    # Run all tests
    pytest.main([__file__, "-v"]) 