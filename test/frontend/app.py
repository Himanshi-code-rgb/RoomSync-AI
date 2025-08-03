"""
Main Streamlit Application for the AI-Powered Roommate Matching System
"""

import streamlit as st
from config import PAGE_CONFIG, COLORS
from api_client import api_client
from components import (
    VoiceSurveyComponent,
    MatchResultsComponent,
    AdminLogsComponent
)

def main():
    """Main application function"""
    # Page configuration
    st.set_page_config(**PAGE_CONFIG)
    
    # Custom CSS for better styling
    st.markdown("""
    <style>
    .main-header {
        background: linear-gradient(90deg, #FF6B9D, #4ECDC4);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #FF6B9D;
    }
    .success-box {
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        border-radius: 5px;
        padding: 1rem;
        margin: 1rem 0;
    }
    .info-box {
        background-color: #d1ecf1;
        border: 1px solid #bee5eb;
        border-radius: 5px;
        padding: 1rem;
        margin: 1rem 0;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>🏠 AI-Powered Roommate Matching System</h1>
        <p>Find your perfect roommate using AI and voice technology</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar navigation
    st.sidebar.markdown("## 🧭 Navigation")
    page = st.sidebar.selectbox(
        "Choose a section:",
        ["🎤 Voice Survey", "💕 Find Matches", "📊 Admin Dashboard", "ℹ️ About"]
    )
    
    # API health check
    if not api_client.check_health():
        st.error("⚠️ Backend API is not available. Please make sure the FastAPI server is running on http://localhost:8000")
        st.stop()
    
    # Page routing
    if page == "🎤 Voice Survey":
        render_voice_survey_page()
    elif page == "💕 Find Matches":
        render_match_results_page()
    elif page == "📊 Admin Dashboard":
        render_admin_dashboard_page()
    elif page == "ℹ️ About":
        render_about_page()
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #666; padding: 1rem;">
        <p>Built with ❤️ for women's co-living spaces</p>
        <p>Powered by FastAPI + Streamlit + AI</p>
    </div>
    """, unsafe_allow_html=True)

def render_voice_survey_page():
    """Render the voice survey page"""
    st.markdown("## 🎤 Create Your Profile")
    st.markdown("Start by taking our voice survey to create your roommate profile!")
    
    # Voice survey component
    voice_survey = VoiceSurveyComponent()
    voice_survey.render()
    
    # Quick tips
    with st.expander("💡 Tips for Better Matches"):
        st.markdown("""
        - **Be honest** about your preferences - it helps find better matches
        - **Consider your lifestyle** when answering questions
        - **Think about your ideal roommate** when choosing preferences
        - **Budget realistically** for your room preferences
        """)

def render_match_results_page():
    """Render the match results page"""
    st.markdown("## 💕 Find Your Perfect Roommate")
    st.markdown("Enter your User ID to see your AI-powered matches!")
    
    # Match results component
    match_results = MatchResultsComponent()
    match_results.render()
    
    # Quick help
    with st.expander("❓ How to get matches"):
        st.markdown("""
        1. **Create a profile** using the Voice Survey section
        2. **Get your User ID** after profile creation
        3. **Enter your User ID** in this section
        4. **View your matches** and compatibility scores
        5. **Accept or decline** matches based on your preference
        """)

def render_admin_dashboard_page():
    """Render the admin dashboard page"""
    st.markdown("## 📊 Admin Dashboard")
    st.markdown("System overview and user analytics for administrators")
    
    # Admin logs component
    admin_logs = AdminLogsComponent()
    admin_logs.render()
    
    # Admin tips
    with st.expander("🔧 Admin Features"):
        st.markdown("""
        - **System Overview**: View total users, rooms, and matches
        - **User Analytics**: Monitor user profiles and preferences
        - **Match Statistics**: Track compatibility scores and success rates
        - **Room Management**: Monitor room availability and occupancy
        - **Feedback Analysis**: Review user feedback and ratings
        """)

def render_about_page():
    """Render the about page"""
    st.markdown("## ℹ️ About the System")
    
    st.markdown("""
    ### 🤖 AI-Powered Matching
    Our system uses advanced machine learning algorithms to match roommates based on:
    - **Sleep schedules** (early bird vs night owl)
    - **Social energy** (introvert vs extrovert)
    - **Work patterns** (9-5 vs shift work)
    - **Cleanliness standards** (low, medium, high)
    - **Pet preferences** (yes/no)
    
    ### 🎤 Voice Technology
    We simulate voice-based profile creation using:
    - **Natural language processing** to understand preferences
    - **5-question micro-survey** for quick profile setup
    - **Structured data extraction** for accurate matching
    
    ### 🏠 Smart Room Allocation
    Our system considers:
    - **Room type preferences** (twin vs single)
    - **Budget constraints** and affordability
    - **Floor and window preferences**
    - **Pet policies** and restrictions
    
    ### 💕 Compatibility Scoring
    Each match includes:
    - **Overall compatibility score** (0-100%)
    - **Individual category scores** for detailed insights
    - **Human-readable explanations** of why matches work
    - **Room suggestions** based on preferences
    
    ### 🔐 Security & Privacy
    - **API key authentication** for admin access
    - **Data validation** and sanitization
    - **Secure profile storage** in database
    - **Privacy-focused design** for women's co-living
    """)
    
    # Technical details
    with st.expander("🔧 Technical Details"):
        st.markdown("""
        **Backend Stack:**
        - FastAPI for RESTful API
        - SQLAlchemy for database ORM
        - scikit-learn for ML matching
        - PostgreSQL/SQLite for data storage
        
        **Frontend Stack:**
        - Streamlit for web interface
        - Requests for API communication
        - Pandas for data display
        - Custom components for modularity
        
        **AI Features:**
        - K-Nearest Neighbors algorithm
        - Weighted compatibility scoring
        - Voice conversation simulation
        - Personality trait analysis
        """)

if __name__ == "__main__":
    main() 