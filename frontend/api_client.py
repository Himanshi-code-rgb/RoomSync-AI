"""
API Client for communicating with the FastAPI backend
"""

import requests
import streamlit as st
from typing import Dict, List, Optional, Any
from config import API_BASE_URL, API_ENDPOINTS

class APIClient:
    """Client for communicating with the Roommate Matching API"""
    
    def __init__(self, base_url: str = API_BASE_URL):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        })
    
    def _make_request(self, method: str, endpoint: str, **kwargs) -> Optional[Dict]:
        """Make HTTP request to the API"""
        try:
            url = f"{self.base_url}{endpoint}"
            response = self.session.request(method, url, **kwargs)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            st.error(f"API Error: {str(e)}")
            return None
    
    def check_health(self) -> bool:
        """Check if the API is healthy"""
        response = self._make_request("GET", API_ENDPOINTS["health"])
        return response is not None and response.get("status") == "healthy"
    
    def submit_profile(self, profile_data: Dict) -> Optional[Dict]:
        """Submit a user profile"""
        return self._make_request("POST", API_ENDPOINTS["submit_profile"], json=profile_data)
    
    def get_match_result(self, user_id: int) -> Optional[List[Dict]]:
        """Get match results for a user"""
        return self._make_request("GET", f"{API_ENDPOINTS['match_result']}/{user_id}")
    
    def get_admin_logs(self) -> Optional[Dict]:
        """Get admin logs (requires API key)"""
        headers = {"X-API-Key": "admin-secret-key-2024"}
        return self._make_request("GET", API_ENDPOINTS["admin_logs"], headers=headers)
    
    def start_voice_conversation(self) -> Optional[Dict]:
        """Start a voice conversation"""
        return self._make_request("POST", API_ENDPOINTS["voice_start"])
    
    def simulate_voice_conversation(self, responses: List[str]) -> Optional[Dict]:
        """Simulate a voice conversation with responses"""
        return self._make_request("POST", API_ENDPOINTS["voice_simulate"], json=responses)

# Global API client instance
api_client = APIClient() 