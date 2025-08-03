"""
Match Results Component for displaying roommate matches
"""

import streamlit as st
from api_client import api_client
from components.personality_badges import PersonalityBadgesComponent

class MatchResultsComponent:
    """Component for displaying match results"""
    
    def render(self) -> None:
        """Render the match results component"""
        st.markdown("## 💕 Find Your Perfect Roommate")
        st.markdown("### Enter your User ID to see your matches")
        
        # User ID input
        col1, col2 = st.columns([2, 1])
        
        with col1:
            user_id = st.text_input(
                "Your User ID",
                value=st.session_state.get("user_id", ""),
                placeholder="Enter your User ID (e.g., 1)",
                help="Enter the User ID you received after creating your profile"
            )
        
        with col2:
            if st.button("🔍 Find Matches", type="primary", use_container_width=True):
                if user_id:
                    self._get_matches(int(user_id))
                else:
                    st.error("Please enter a User ID!")
        
        # Display matches if available
        if "matches" in st.session_state and st.session_state.matches:
            self._display_matches()
    
    def _get_matches(self, user_id: int) -> None:
        """Get matches for a user"""
        with st.spinner("🔍 Finding your perfect matches..."):
            matches = api_client.get_match_result(user_id)
            
            if matches:
                st.session_state.matches = matches
                st.success(f"✅ Found {len(matches)} potential matches!")
            else:
                st.error("❌ No matches found. Try creating more profiles first!")
                st.session_state.matches = None
    
    def _display_matches(self) -> None:
        """Display the matches"""
        matches = st.session_state.matches
        
        if not matches:
            st.info("No matches available. Create more profiles to see matches!")
            return
        
        st.markdown("### 🎯 Your Top Matches")
        
        # Display each match
        for i, match in enumerate(matches[:3]):  # Show top 3 matches
            with st.container():
                st.markdown("---")
                
                # Match header
                col1, col2 = st.columns([3, 1])
                
                with col1:
                    matched_user = match.get("matched_user", {})
                    st.markdown(f"#### 👤 **{matched_user.get('name', 'Unknown')}**")
                    
                    # Compatibility score
                    score = match.get("compatibility_score", 0)
                    st.markdown(f"**Compatibility Score: {score:.1f}%**")
                    
                    # Progress bar for compatibility
                    st.progress(score / 100)
                    
                    # Score interpretation
                    if score >= 80:
                        st.success("🌟 Excellent Match!")
                    elif score >= 60:
                        st.info("👍 Good Match")
                    elif score >= 40:
                        st.warning("🤔 Moderate Match")
                    else:
                        st.error("⚠️ Low Compatibility")
                
                with col2:
                    # Suggested room
                    suggested_room = match.get("suggested_room", {})
                    if suggested_room:
                        room_number = suggested_room.get("room_number", "N/A")
                        room_type = suggested_room.get("room_type", "Unknown")
                        monthly_rent = suggested_room.get("monthly_rent", 0)
                        
                        st.markdown("#### 🏠 Suggested Room")
                        st.markdown(f"**Room:** {room_number}")
                        st.markdown(f"**Type:** {room_type.title()}")
                        st.markdown(f"**Rent:** ${monthly_rent}/month")
                    else:
                        st.markdown("#### 🏠 Room")
                        st.info("No room suggestion available")
                
                # Personality badges for matched user
                st.markdown("#### 🏷️ Your Match's Personality")
                PersonalityBadgesComponent.display_badges(matched_user)
                
                # Compatibility badges
                PersonalityBadgesComponent.display_compatibility_badges(match)
                
                # Match explanation
                match_reason = match.get("match_reason", "No explanation available")
                st.markdown(f"#### 💭 Why This Match Works")
                st.info(f"💡 {match_reason}")
                
                # Individual compatibility scores
                self._display_individual_scores(match)
                
                # Action buttons
                col1, col2, col3 = st.columns(3)
                with col1:
                    if st.button(f"👍 Accept Match {i+1}", key=f"accept_{i}"):
                        st.success("✅ Match accepted! We'll connect you soon.")
                
                with col2:
                    if st.button(f"👎 Decline Match {i+1}", key=f"decline_{i}"):
                        st.info("👎 Match declined. We'll find you better options.")
                
                with col3:
                    if st.button(f"💬 Message {i+1}", key=f"message_{i}"):
                        st.info("💬 Messaging feature coming soon!")
    
    def _display_individual_scores(self, match: dict) -> None:
        """Display individual compatibility scores"""
        scores = match.get("individual_scores", {})
        
        if not scores:
            return
        
        st.markdown("#### 📊 Detailed Compatibility Breakdown")
        
        # Create columns for scores
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if "sleep_compatibility" in scores:
                score = scores["sleep_compatibility"]
                st.metric("🌅 Sleep", f"{score:.1%}")
                st.progress(score)
            
            if "social_compatibility" in scores:
                score = scores["social_compatibility"]
                st.metric("🎉 Social", f"{score:.1%}")
                st.progress(score)
        
        with col2:
            if "work_compatibility" in scores:
                score = scores["work_compatibility"]
                st.metric("💼 Work", f"{score:.1%}")
                st.progress(score)
            
            if "cleanliness_compatibility" in scores:
                score = scores["cleanliness_compatibility"]
                st.metric("🧼 Cleanliness", f"{score:.1%}")
                st.progress(score)
        
        with col3:
            if "pets_compatibility" in scores:
                score = scores["pets_compatibility"]
                st.metric("🐾 Pets", f"{score:.1%}")
                st.progress(score) 