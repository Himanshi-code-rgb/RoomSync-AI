from pydantic import BaseModel
from typing import Optional, List, Dict, Any

class VoiceInput(BaseModel):
    conversation_id: str
    audio_data: Optional[str] = None  # Base64 encoded audio
    transcript: Optional[str] = None
    user_responses: Optional[Dict[str, Any]] = None

class VoiceResponse(BaseModel):
    conversation_id: str
    questions: List[str]
    current_question: int
    is_complete: bool
    extracted_preferences: Optional[Dict[str, Any]] = None
    next_question: Optional[str] = None 