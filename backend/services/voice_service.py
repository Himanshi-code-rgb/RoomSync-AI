import json
import uuid
from typing import Dict, List, Optional, Any
from datetime import datetime
from ..models.user import SleepTime, SocialLevel, WorkHours, Cleanliness, Pets

class VoiceService:
    def __init__(self):
        self.conversations = {}  # Store active conversations
        self.questions = [
            "What's your preferred sleep schedule? Are you an early bird or night owl?",
            "How would you describe your social energy? Are you more introverted or extroverted?",
            "What are your typical work hours? Do you work a regular 9-to-5 or shift work?",
            "How would you rate your cleanliness standards? Low, medium, or high?",
            "Do you have or plan to have pets? Yes or no?"
        ]
        self.question_mapping = {
            0: "sleep_time",
            1: "social_level", 
            2: "work_hours",
            3: "cleanliness",
            4: "pets"
        }
        self.response_mapping = {
            "sleep_time": {
                "early": ["early", "early bird", "morning person", "early riser"],
                "late": ["late", "night owl", "late sleeper", "night person"]
            },
            "social_level": {
                "introvert": ["introvert", "introverted", "quiet", "reserved", "private"],
                "extrovert": ["extrovert", "extroverted", "outgoing", "social", "energetic"]
            },
            "work_hours": {
                "9-5": ["9-5", "nine to five", "regular", "standard", "day shift"],
                "shift": ["shift", "irregular", "night shift", "rotating", "flexible"]
            },
            "cleanliness": {
                "low": ["low", "relaxed", "casual", "not strict"],
                "medium": ["medium", "moderate", "balanced", "reasonable"],
                "high": ["high", "strict", "very clean", "organized", "neat"]
            },
            "pets": {
                "yes": ["yes", "have pets", "plan to have", "pet owner"],
                "no": ["no", "no pets", "don't have", "not planning"]
            }
        }
    
    def start_conversation(self) -> Dict[str, Any]:
        """Start a new voice conversation"""
        conversation_id = str(uuid.uuid4())
        
        conversation = {
            "id": conversation_id,
            "current_question": 0,
            "responses": {},
            "started_at": datetime.now().isoformat(),
            "is_complete": False,
            "extracted_preferences": {}
        }
        
        self.conversations[conversation_id] = conversation
        
        return {
            "conversation_id": conversation_id,
            "questions": self.questions,
            "current_question": 0,
            "is_complete": False,
            "next_question": self.questions[0],
            "extracted_preferences": {}
        }
    
    def process_voice_input(self, conversation_id: str, voice_input: Dict[str, Any]) -> Dict[str, Any]:
        """Process voice input and extract preferences"""
        if conversation_id not in self.conversations:
            return {"error": "Conversation not found"}
        
        conversation = self.conversations[conversation_id]
        current_q = conversation["current_question"]
        
        if current_q >= len(self.questions):
            return {"error": "Conversation already complete"}
        
        # Extract transcript from voice input
        transcript = voice_input.get("transcript", "").lower()
        
        # Process the response
        question_key = self.question_mapping[current_q]
        extracted_value = self._extract_preference(question_key, transcript)
        
        if extracted_value:
            conversation["responses"][question_key] = extracted_value
            conversation["extracted_preferences"][question_key] = extracted_value
            
            # Move to next question
            conversation["current_question"] += 1
            
            # Check if conversation is complete
            if conversation["current_question"] >= len(self.questions):
                conversation["is_complete"] = True
                return self._get_conversation_summary(conversation_id)
            else:
                next_q = conversation["current_question"]
                return {
                    "conversation_id": conversation_id,
                    "questions": self.questions,
                    "current_question": next_q,
                    "is_complete": False,
                    "next_question": self.questions[next_q],
                    "extracted_preferences": conversation["extracted_preferences"]
                }
        else:
            # Could not extract preference, ask for clarification
            return {
                "conversation_id": conversation_id,
                "questions": self.questions,
                "current_question": current_q,
                "is_complete": False,
                "next_question": f"Could you please clarify: {self.questions[current_q]}",
                "extracted_preferences": conversation["extracted_preferences"],
                "clarification_needed": True
            }
    
    def _extract_preference(self, question_key: str, transcript: str) -> Optional[str]:
        """Extract preference from transcript"""
        if question_key not in self.response_mapping:
            return None
        
        transcript_words = transcript.split()
        
        for value, keywords in self.response_mapping[question_key].items():
            for keyword in keywords:
                if keyword in transcript_words or keyword in transcript:
                    return value
        
        return None
    
    def _get_conversation_summary(self, conversation_id: str) -> Dict[str, Any]:
        """Get summary of completed conversation"""
        conversation = self.conversations[conversation_id]
        
        return {
            "conversation_id": conversation_id,
            "questions": self.questions,
            "current_question": len(self.questions),
            "is_complete": True,
            "extracted_preferences": conversation["extracted_preferences"],
            "summary": "Conversation completed successfully!"
        }
    
    def get_conversation(self, conversation_id: str) -> Optional[Dict[str, Any]]:
        """Get conversation details"""
        return self.conversations.get(conversation_id)
    
    def simulate_voice_input(self, conversation_id: str, responses: List[str]) -> Dict[str, Any]:
        """Simulate voice input for testing"""
        result = None
        
        for i, response in enumerate(responses):
            voice_input = {
                "transcript": response,
                "audio_data": f"simulated_audio_{i}",
                "timestamp": datetime.now().isoformat()
            }
            
            result = self.process_voice_input(conversation_id, voice_input)
            
            if result.get("is_complete"):
                break
        
        return result
    
    def extract_user_preferences(self, conversation_id: str) -> Dict[str, Any]:
        """Extract structured user preferences from conversation"""
        conversation = self.conversations.get(conversation_id)
        if not conversation or not conversation["is_complete"]:
            return {}
        
        preferences = conversation["extracted_preferences"]
        
        # Convert to proper enum values
        structured_preferences = {}
        
        if "sleep_time" in preferences:
            structured_preferences["sleep_time"] = SleepTime(preferences["sleep_time"])
        
        if "social_level" in preferences:
            structured_preferences["social_level"] = SocialLevel(preferences["social_level"])
        
        if "work_hours" in preferences:
            structured_preferences["work_hours"] = WorkHours(preferences["work_hours"])
        
        if "cleanliness" in preferences:
            structured_preferences["cleanliness"] = Cleanliness(preferences["cleanliness"])
        
        if "pets" in preferences:
            structured_preferences["pets"] = Pets(preferences["pets"])
        
        return structured_preferences 