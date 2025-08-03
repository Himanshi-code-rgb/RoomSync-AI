"""
Personality Badges Component for displaying user traits
"""

import streamlit as st
from config import PERSONALITY_BADGES

class PersonalityBadgesComponent:
    """Component for displaying personality badges"""
    
    @staticmethod
    def display_badges(user_data: dict) -> None:
        """Display personality badges for a user"""
        if not user_data:
            return
        
        st.markdown("### 🏷️ Personality Traits")
        
        # Create columns for badges
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if user_data.get("sleep_time"):
                badge = PERSONALITY_BADGES["sleep_time"].get(user_data["sleep_time"], "❓ Unknown")
                st.markdown(f"**{badge}**")
            
            if user_data.get("social_level"):
                badge = PERSONALITY_BADGES["social_level"].get(user_data["social_level"], "❓ Unknown")
                st.markdown(f"**{badge}**")
        
        with col2:
            if user_data.get("work_hours"):
                badge = PERSONALITY_BADGES["work_hours"].get(user_data["work_hours"], "❓ Unknown")
                st.markdown(f"**{badge}**")
            
            if user_data.get("cleanliness"):
                badge = PERSONALITY_BADGES["cleanliness"].get(user_data["cleanliness"], "❓ Unknown")
                st.markdown(f"**{badge}**")
        
        with col3:
            if user_data.get("pets"):
                badge = PERSONALITY_BADGES["pets"].get(user_data["pets"], "❓ Unknown")
                st.markdown(f"**{badge}**")
    
    @staticmethod
    def display_compatibility_badges(match_data: dict) -> None:
        """Display compatibility badges for a match"""
        if not match_data:
            return
        
        st.markdown("### 💕 Compatibility Highlights")
        
        # Get individual scores
        scores = match_data.get("individual_scores", {})
        
        # Create columns for compatibility badges
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if scores.get("sleep_compatibility"):
                score = scores["sleep_compatibility"]
                if score >= 0.8:
                    st.markdown("🌅 **Sleep Compatible**")
                elif score >= 0.5:
                    st.markdown("😴 **Moderate Sleep Match**")
                else:
                    st.markdown("⏰ **Different Sleep Patterns**")
            
            if scores.get("social_compatibility"):
                score = scores["social_compatibility"]
                if score >= 0.8:
                    st.markdown("🎉 **Socially Compatible**")
                elif score >= 0.5:
                    st.markdown("🤝 **Balanced Social Match**")
                else:
                    st.markdown("🔄 **Different Social Energy**")
        
        with col2:
            if scores.get("work_compatibility"):
                score = scores["work_compatibility"]
                if score >= 0.8:
                    st.markdown("💼 **Work Schedule Match**")
                elif score >= 0.5:
                    st.markdown("⏰ **Flexible Work Match**")
                else:
                    st.markdown("🕐 **Different Work Hours**")
            
            if scores.get("cleanliness_compatibility"):
                score = scores["cleanliness_compatibility"]
                if score >= 0.8:
                    st.markdown("🧼 **Cleanliness Match**")
                elif score >= 0.5:
                    st.markdown("⚖️ **Moderate Cleanliness**")
                else:
                    st.markdown("🧹 **Different Standards**")
        
        with col3:
            if scores.get("pets_compatibility"):
                score = scores["pets_compatibility"]
                if score >= 0.8:
                    st.markdown("🐾 **Pet Preference Match**")
                else:
                    st.markdown("🏠 **Pet Preference Mismatch**") 