"""
Voice Survey Component for simulating voice-based profile input
"""

import streamlit as st
from api_client import api_client
from config import VOICE_QUESTIONS, PERSONALITY_BADGES
from components.personality_badges import PersonalityBadgesComponent

class VoiceSurveyComponent:
    """Component for voice survey simulation"""
    
    def __init__(self):
        self.questions = VOICE_QUESTIONS
        self.responses = {}
    
    def render(self) -> None:
        """Render the voice survey component"""
        st.markdown("## 🎤 Voice Survey Simulation")
        st.markdown("### Simulate the 5-question voice survey to create your profile")
        
        # Voice survey toggle
        with st.expander("🎧 Start Voice Survey", expanded=True):
            st.markdown("**Imagine you're having a voice conversation with our AI assistant!**")
            
            # Question 1: Sleep Time
            st.markdown(f"**Question 1:** {self.questions[0]}")
            sleep_time = st.selectbox(
                "Your response:",
                ["early", "late"],
                format_func=lambda x: "🌅 Early bird" if x == "early" else "🌙 Night owl",
                key="sleep_time"
            )
            self.responses["sleep_time"] = sleep_time
            
            # Question 2: Social Level
            st.markdown(f"**Question 2:** {self.questions[1]}")
            social_level = st.selectbox(
                "Your response:",
                ["introvert", "extrovert"],
                format_func=lambda x: "🤫 Introvert" if x == "introvert" else "🎉 Extrovert",
                key="social_level"
            )
            self.responses["social_level"] = social_level
            
            # Question 3: Work Hours
            st.markdown(f"**Question 3:** {self.questions[2]}")
            work_hours = st.selectbox(
                "Your response:",
                ["9-5", "shift"],
                format_func=lambda x: "💼 Regular 9-5" if x == "9-5" else "🔄 Shift work",
                key="work_hours"
            )
            self.responses["work_hours"] = work_hours
            
            # Question 4: Cleanliness
            st.markdown(f"**Question 4:** {self.questions[3]}")
            cleanliness = st.selectbox(
                "Your response:",
                ["low", "medium", "high"],
                format_func=lambda x: {
                    "low": "😌 Relaxed",
                    "medium": "⚖️ Balanced", 
                    "high": "🧼 Very clean"
                }[x],
                key="cleanliness"
            )
            self.responses["cleanliness"] = cleanliness
            
            # Question 5: Pets
            st.markdown(f"**Question 5:** {self.questions[4]}")
            pets = st.selectbox(
                "Your response:",
                ["yes", "no"],
                format_func=lambda x: "🐾 Yes, I have/want pets" if x == "yes" else "🏠 No pets",
                key="pets"
            )
            self.responses["pets"] = pets
        
        # Profile preview
        st.markdown("### 📋 Your Profile Preview")
        self._display_profile_preview()
        
        # Additional profile information
        st.markdown("### 📝 Additional Information")
        col1, col2 = st.columns(2)
        
        with col1:
            name = st.text_input("Full Name", placeholder="Enter your full name")
            email = st.text_input("Email", placeholder="your.email@example.com")
            phone = st.text_input("Phone (optional)", placeholder="+1-555-0123")
        
        with col2:
            budget_min = st.number_input("Minimum Budget ($)", min_value=0, value=800, step=50)
            budget_max = st.number_input("Maximum Budget ($)", min_value=0, value=1200, step=50)
            room_type = st.selectbox("Room Type Preference", ["twin", "single"], format_func=lambda x: "👥 Twin Room" if x == "twin" else "👤 Single Room")
        
        # Submit button
        if st.button("🚀 Submit Profile", type="primary", use_container_width=True):
            self._submit_profile(name, email, phone, budget_min, budget_max, room_type)
    
    def _display_profile_preview(self) -> None:
        """Display a preview of the user's profile"""
        if not self.responses:
            return
        
        # Create profile data for preview
        profile_data = {
            "name": "Preview User",
            "email": "preview@example.com",
            "sleep_time": self.responses.get("sleep_time"),
            "social_level": self.responses.get("social_level"),
            "work_hours": self.responses.get("work_hours"),
            "cleanliness": self.responses.get("cleanliness"),
            "pets": self.responses.get("pets")
        }
        
        # Display personality badges
        PersonalityBadgesComponent.display_badges(profile_data)
        
        # Display voice simulation info
        st.info("🎤 This simulates the voice conversation that would extract your preferences!")
    
    def _submit_profile(self, name: str, email: str, phone: str, budget_min: int, budget_max: int, room_type: str) -> None:
        """Submit the profile to the backend"""
        if not name or not email:
            st.error("Please provide your name and email!")
            return
        
        # Prepare profile data
        profile_data = {
            "name": name,
            "email": email,
            "phone": phone if phone else None,
            "sleep_time": self.responses.get("sleep_time"),
            "social_level": self.responses.get("social_level"),
            "work_hours": self.responses.get("work_hours"),
            "cleanliness": self.responses.get("cleanliness"),
            "pets": self.responses.get("pets"),
            "budget_min": budget_min,
            "budget_max": budget_max,
            "room_type_preference": room_type
        }
        
        # Show loading
        with st.spinner("🎤 Processing your voice survey and creating your profile..."):
            # First simulate voice conversation
            voice_responses = [
                self.responses.get("sleep_time", "early"),
                self.responses.get("social_level", "introvert"),
                self.responses.get("work_hours", "9-5"),
                self.responses.get("cleanliness", "medium"),
                self.responses.get("pets", "no")
            ]
            
            voice_result = api_client.simulate_voice_conversation(voice_responses)
            
            if voice_result:
                st.success("🎤 Voice conversation processed successfully!")
            
            # Submit profile
            result = api_client.submit_profile(profile_data)
            
            if result:
                user_id = result.get("id")
                st.success(f"✅ Profile created successfully! Your User ID is: **{user_id}**")
                st.balloons()
                
                # Store user ID in session state
                st.session_state.user_id = user_id
                st.session_state.user_profile = result
                
                # Display success message with next steps
                st.info(f"""
                🎉 **Welcome to the community!**
                
                **Next Steps:**
                1. Use your User ID **{user_id}** to find matches
                2. Check the "Find Matches" section below
                3. View your matches and compatibility scores
                """)
            else:
                st.error("❌ Failed to create profile. Please try again.") 