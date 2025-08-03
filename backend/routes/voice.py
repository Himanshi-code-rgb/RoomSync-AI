from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import Dict, Any
from ..database import get_db
from ..schemas.voice import VoiceInput, VoiceResponse
from ..services.voice_service import VoiceService

router = APIRouter(prefix="/voice", tags=["voice"])

@router.post("/start-conversation", response_model=Dict[str, Any])
def start_voice_conversation():
    """
    Start a new voice conversation for the 5-question micro-survey.
    
    Simulates integration with Omnidim.io's Voice API to begin
    the roommate preference collection process.
    """
    try:
        voice_service = VoiceService()
        result = voice_service.start_conversation()
        return result
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error starting voice conversation: {str(e)}"
        )

@router.post("/process-input", response_model=Dict[str, Any])
def process_voice_input(voice_input: VoiceInput):
    """
    Process voice input and extract user preferences.
    
    Accepts voice data (audio or transcript) and processes it to
    extract structured preference data for roommate matching.
    """
    try:
        voice_service = VoiceService()
        result = voice_service.process_voice_input(
            voice_input.conversation_id,
            voice_input.dict()
        )
        
        if "error" in result:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=result["error"]
            )
        
        return result
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error processing voice input: {str(e)}"
        )

@router.get("/conversation/{conversation_id}", response_model=Dict[str, Any])
def get_conversation(conversation_id: str):
    """Get conversation details and current status"""
    try:
        voice_service = VoiceService()
        conversation = voice_service.get_conversation(conversation_id)
        
        if not conversation:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Conversation not found"
            )
        
        return conversation
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error retrieving conversation: {str(e)}"
        )

@router.post("/simulate-conversation", response_model=Dict[str, Any])
def simulate_voice_conversation(responses: list[str]):
    """
    Simulate a complete voice conversation for testing.
    
    This endpoint allows testing the voice conversation flow
    by providing a list of text responses to the 5 questions.
    """
    try:
        voice_service = VoiceService()
        
        # Start conversation
        conversation = voice_service.start_conversation()
        conversation_id = conversation["conversation_id"]
        
        # Process responses
        result = voice_service.simulate_voice_input(conversation_id, responses)
        
        return {
            "conversation_id": conversation_id,
            "simulation_result": result,
            "extracted_preferences": voice_service.extract_user_preferences(conversation_id)
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error simulating conversation: {str(e)}"
        )

@router.get("/extract-preferences/{conversation_id}", response_model=Dict[str, Any])
def extract_preferences(conversation_id: str):
    """Extract structured user preferences from a completed conversation"""
    try:
        voice_service = VoiceService()
        preferences = voice_service.extract_user_preferences(conversation_id)
        
        if not preferences:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Conversation not complete or preferences not found"
            )
        
        return {
            "conversation_id": conversation_id,
            "preferences": preferences
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error extracting preferences: {str(e)}"
        ) 