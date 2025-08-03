"""
Configuration settings for the Roommate Matching System Frontend
"""

# API Configuration
API_BASE_URL = "http://localhost:8000"
API_ENDPOINTS = {
    "submit_profile": "/users/submit-profile",
    "match_result": "/matches/match-result",
    "admin_logs": "/admin/logs",
    "voice_start": "/voice/start-conversation",
    "voice_simulate": "/voice/simulate-conversation",
    "health": "/health"
}

# Voice Survey Questions
VOICE_QUESTIONS = [
    "What's your preferred sleep schedule? Are you an early bird or night owl?",
    "How would you describe your social energy? Are you more introverted or extroverted?",
    "What are your typical work hours? Do you work a regular 9-to-5 or shift work?",
    "How would you rate your cleanliness standards? Low, medium, or high?",
    "Do you have or plan to have pets? Yes or no?"
]

# Personality Badges
PERSONALITY_BADGES = {
    "sleep_time": {
        "early": "🌅 Early Bird",
        "late": "🌙 Night Owl"
    },
    "social_level": {
        "introvert": "🤫 Introvert",
        "extrovert": "🎉 Extrovert"
    },
    "work_hours": {
        "9-5": "💼 9-5 Worker",
        "shift": "🔄 Shift Worker"
    },
    "cleanliness": {
        "low": "😌 Relaxed",
        "medium": "⚖️ Balanced",
        "high": "🧼 Neat Freak"
    },
    "pets": {
        "yes": "🐾 Pet Lover",
        "no": "🏠 Pet-Free"
    }
}

# UI Configuration
PAGE_CONFIG = {
    "page_title": "Roommate Matching System",
    "page_icon": "🏠",
    "layout": "wide",
    "initial_sidebar_state": "expanded"
}

# Color Scheme
COLORS = {
    "primary": "#FF6B9D",  # Pink for women-focused design
    "secondary": "#4ECDC4",  # Teal
    "accent": "#45B7D1",  # Blue
    "success": "#96CEB4",  # Green
    "warning": "#FFEAA7",  # Yellow
    "error": "#DDA0DD"  # Light purple
} 