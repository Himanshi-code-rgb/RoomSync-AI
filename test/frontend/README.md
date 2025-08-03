# 🏠 AI-Powered Roommate Matching System - Frontend

A beautiful Streamlit frontend for the AI-Powered Roommate Matching System, designed specifically for women's co-living spaces.

## 🎨 Features

### 🎤 Voice Survey Simulation
- **5-question voice survey** simulation with intuitive UI
- **Personality trait selection** with emoji-based options
- **Real-time profile preview** with personality badges
- **Voice conversation simulation** with backend integration

### 💕 Match Results Display
- **Compatibility scoring** with visual progress bars
- **Personality badges** for both users and matches
- **Room suggestions** with pricing and details
- **Detailed compatibility breakdown** by category
- **Match acceptance/decline** functionality

### 📊 Admin Dashboard
- **System overview** with key metrics
- **User analytics** in tabular format
- **Match statistics** and success rates
- **Room management** data
- **Feedback analysis** and ratings

### 🏷️ Personality Badges
- **Visual personality traits** with emojis
- **Compatibility highlights** for matches
- **Individual category scoring** with progress bars
- **Human-readable explanations** for matches

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- FastAPI backend running on `http://localhost:8000`

### Installation

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Start the Streamlit app**
   ```bash
   streamlit run app.py
   ```

4. **Open your browser**
   - Navigate to `http://localhost:8501`
   - The app will automatically check backend connectivity

## 📁 Project Structure

```
frontend/
├── app.py                 # Main Streamlit application
├── config.py              # Configuration and constants
├── api_client.py          # API communication client
├── requirements.txt       # Python dependencies
├── README.md             # This file
└── components/           # UI components
    ├── __init__.py
    ├── voice_survey.py   # Voice survey component
    ├── match_results.py  # Match results component
    ├── admin_logs.py     # Admin dashboard component
    └── personality_badges.py # Personality badges component
```

## 🎯 Usage Guide

### 1. Create Your Profile
1. Navigate to **"🎤 Voice Survey"** section
2. Answer the 5 voice survey questions
3. Fill in additional profile information
4. Click **"🚀 Submit Profile"**
5. Save your **User ID** for later use

### 2. Find Matches
1. Go to **"💕 Find Matches"** section
2. Enter your **User ID**
3. Click **"🔍 Find Matches"**
4. Review your matches and compatibility scores
5. Accept or decline matches as needed

### 3. Admin Dashboard
1. Navigate to **"📊 Admin Dashboard"**
2. Check the **"🔐 I am an admin"** box
3. Click **"🔄 Refresh Admin Data"**
4. View system statistics and user data

## 🎨 Design Features

### Color Scheme
- **Primary**: Pink (#FF6B9D) - Women-focused design
- **Secondary**: Teal (#4ECDC4) - Complementary accent
- **Success**: Green (#96CEB4) - Positive actions
- **Warning**: Yellow (#FFEAA7) - Cautions
- **Error**: Light Purple (#DDA0DD) - Errors

### UI Elements
- **Gradient headers** for visual appeal
- **Emoji icons** throughout the interface
- **Progress bars** for compatibility scores
- **Personality badges** with visual indicators
- **Responsive layout** with columns and containers
- **Loading indicators** for API calls

### User Experience
- **Intuitive navigation** with sidebar
- **Clear section separation** with headers
- **Helpful tooltips** and expandable sections
- **Success/error feedback** for all actions
- **Session state management** for user data

## 🔧 Configuration

### API Settings
Edit `config.py` to modify:
- **API base URL** (default: `http://localhost:8000`)
- **Voice survey questions**
- **Personality badges**
- **Color scheme**
- **Page configuration**

### Customization
- **Add new personality traits** in `PERSONALITY_BADGES`
- **Modify voice questions** in `VOICE_QUESTIONS`
- **Change color scheme** in `COLORS`
- **Update page settings** in `PAGE_CONFIG`

## 🧪 Testing

### Manual Testing
1. **Create multiple profiles** with different preferences
2. **Test match generation** between different users
3. **Verify admin dashboard** with various data scenarios
4. **Check responsive design** on different screen sizes

### API Integration Testing
- **Backend connectivity** check on app startup
- **Error handling** for API failures
- **Data validation** for user inputs
- **Session management** for user state

## 🚀 Deployment

### Local Development
```bash
# Terminal 1: Start backend
cd backend
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Terminal 2: Start frontend
cd frontend
streamlit run app.py
```

### Production Deployment
1. **Set up environment variables** for production API URL
2. **Configure CORS** settings in backend
3. **Deploy backend** to cloud platform
4. **Deploy frontend** using Streamlit Cloud or similar
5. **Update API base URL** in production config

## 🔐 Security Considerations

- **API key authentication** for admin access
- **Input validation** on all forms
- **Error handling** without exposing sensitive data
- **Session management** for user state
- **HTTPS enforcement** in production

## 📈 Performance Optimization

- **Lazy loading** of admin data
- **Efficient API calls** with proper caching
- **Optimized dataframes** for large datasets
- **Responsive design** for mobile devices
- **Minimal re-renders** with session state

## 🤝 Contributing

1. **Fork the repository**
2. **Create a feature branch**
3. **Add tests** for new functionality
4. **Ensure UI consistency** with existing design
5. **Submit a pull request**

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For support and questions:
- Check the **"ℹ️ About"** section in the app
- Review the backend API documentation
- Create an issue in the repository

---

**Built with ❤️ for women's co-living spaces** 