# AI-Powered Roommate Matching System

A production-ready backend system for matching women in co-living spaces using FastAPI, machine learning, and voice AI integration.

## 🚀 Features

- **Profile Submission API**: Structured JSON input for user preferences
- **Omnidim Voice Assistant Integration**: 5-question micro-survey via voice
- **ML-Based Matching Algorithm**: K-Nearest Neighbors with compatibility scoring
- **Room Allocation Logic**: Smart room assignment based on preferences
- **Admin Dashboard API**: Comprehensive system monitoring
- **Feedback System**: Match ratings and comments
- **API Key Authentication**: Secure admin access

## 🏗️ Architecture

```
backend/
├── main.py              # FastAPI application entry point
├── database.py          # Database configuration and connection
├── models/              # SQLAlchemy models
│   ├── user.py         # User and preference models
│   ├── room.py         # Room and allocation models
│   ├── match.py        # Match and compatibility models
│   └── feedback.py     # Feedback and rating models
├── schemas/             # Pydantic schemas for validation
├── services/            # Business logic services
│   ├── matching_service.py  # ML-based matching algorithm
│   ├── voice_service.py     # Voice AI integration
│   └── room_service.py      # Room management
├── routes/              # API endpoints
│   ├── users.py        # User management endpoints
│   ├── matches.py      # Matching endpoints
│   ├── rooms.py        # Room management endpoints
│   ├── voice.py        # Voice AI endpoints
│   ├── admin.py        # Admin dashboard endpoints
│   └── feedback.py     # Feedback endpoints
└── utils/               # Utility functions
```

## 🛠️ Installation

### Prerequisites

- Python 3.8+
- PostgreSQL (optional, SQLite used by default)

### Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd roommate-matching-system
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables** (optional)
   ```bash
   # Create .env file
   echo "DATABASE_URL=postgresql://user:password@localhost/roommate_db" > .env
   echo "ADMIN_API_KEY=your-secure-admin-key" >> .env
   ```

4. **Run the application**
   ```bash
   # Development
   uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
   
   # Production
   uvicorn backend.main:app --host 0.0.0.0 --port 8000
   ```

5. **Seed the database** (optional)
   ```bash
   python scripts/seed_data.py
   ```

6. **Run tests**
   ```bash
   pytest tests/ -v
   ```

## 📚 API Documentation

### Base URL
```
http://localhost:8000
```

### Interactive Documentation
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🔌 Core Endpoints

### 1. Profile Submission
```http
POST /users/submit-profile
Content-Type: application/json

{
  "name": "Sarah Johnson",
  "email": "sarah@email.com",
  "phone": "+1-555-0101",
  "sleep_time": "early",
  "social_level": "extrovert",
  "work_hours": "9-5",
  "cleanliness": "high",
  "pets": "no",
  "budget_min": 800,
  "budget_max": 1200,
  "room_type_preference": "twin",
  "floor_preference": "upper",
  "window_preference": "yes"
}
```

### 2. Voice Conversation
```http
POST /voice/start-conversation
POST /voice/process-input
POST /voice/simulate-conversation

# Simulate complete conversation
{
  "responses": ["early", "extrovert", "9-5", "high", "no"]
}
```

### 3. Match Results
```http
GET /matches/match-result/{user_id}

# Response includes:
{
  "matched_user": {...},
  "compatibility_score": 85.5,
  "individual_scores": {...},
  "match_reason": "Good match due to similar sleep schedules and cleanliness levels",
  "suggested_room": {...}
}
```

### 4. Room Management
```http
GET /rooms/available
GET /rooms/compatible/{user_id}
POST /rooms/assign/{user_id}/{room_id}
```

### 5. Admin Dashboard
```http
GET /admin/logs
Headers: X-API-Key: admin-secret-key-2024

# Returns comprehensive system data:
{
  "summary": {...},
  "users": [...],
  "rooms": [...],
  "matches": [...],
  "feedback": [...]
}
```

### 6. Feedback System
```http
POST /feedback/
{
  "user_id": 1,
  "match_id": 1,
  "rating": 4.5,
  "comments": "Great match!",
  "feedback_type": "general"
}
```

## 🤖 Machine Learning Features

### Compatibility Algorithm
The system uses a weighted scoring algorithm considering:

- **Sleep Schedule** (25% weight): Early vs Late compatibility
- **Social Level** (20% weight): Introvert vs Extrovert compatibility
- **Work Hours** (20% weight): 9-5 vs Shift work compatibility
- **Cleanliness** (25% weight): Low/Medium/High standards compatibility
- **Pets** (10% weight): Pet preference compatibility

### K-Nearest Neighbors Model
- Trains on existing user profiles
- Uses scikit-learn for ML operations
- Provides similarity-based recommendations

## 🎤 Voice AI Integration

### Omnidim Voice API Simulation
The system simulates integration with Omnidim.io's Voice API:

1. **5-Question Micro-Survey**:
   - Sleep schedule preference
   - Social energy level
   - Work schedule type
   - Cleanliness standards
   - Pet preferences

2. **Natural Language Processing**:
   - Extracts structured data from voice responses
   - Handles variations in user responses
   - Provides clarification when needed

3. **Conversation Management**:
   - Tracks conversation state
   - Stores voice interaction data
   - Enables conversation resumption

## 🏠 Room Allocation Logic

### Smart Room Matching
- **Capacity Management**: Tracks room occupancy
- **Preference Matching**: Aligns user preferences with room features
- **Budget Considerations**: Matches users with affordable rooms
- **Compatibility Scoring**: Ranks rooms by user preference fit

### Room Features
- Room type (twin/single)
- Floor level preferences
- Window availability
- Pet policies
- Amenities and pricing

## 🔐 Security Features

### API Key Authentication
- Admin endpoints protected with API keys
- Configurable via environment variables
- Secure header-based authentication

### Data Validation
- Pydantic schemas for input validation
- SQL injection protection via SQLAlchemy
- Enum-based preference validation

## 📊 Monitoring & Analytics

### Admin Dashboard Features
- **User Statistics**: Total users, voice adoption rates
- **Room Statistics**: Occupancy rates, availability
- **Match Statistics**: Compatibility scores, acceptance rates
- **Feedback Analytics**: Rating distributions, sentiment analysis

### System Health
- Health check endpoints
- Database connection monitoring
- Performance metrics

## 🧪 Testing

### Test Coverage
```bash
# Run all tests
pytest tests/ -v

# Run specific test categories
pytest tests/test_api.py::test_submit_profile -v
pytest tests/test_api.py::test_match_result -v
pytest tests/test_api.py::test_voice_conversation -v
```

### Sample Data
The system includes comprehensive sample data:
- 5 diverse user profiles
- 5 different room configurations
- Generated matches and feedback
- Simulated voice conversations

## 🚀 Deployment

### Production Considerations
1. **Database**: Use PostgreSQL for production
2. **Environment Variables**: Set secure API keys
3. **CORS**: Configure allowed origins
4. **HTTPS**: Enable SSL/TLS
5. **Monitoring**: Add logging and metrics

### Docker Support
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## 📈 Performance

### Optimizations
- Database indexing on frequently queried fields
- Efficient ML model training and caching
- Pagination for large datasets
- Connection pooling for database operations

### Scalability
- Modular architecture for easy scaling
- Stateless API design
- Horizontal scaling support
- Microservice-ready structure

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Add tests for new functionality
4. Ensure all tests pass
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For support and questions:
- Create an issue in the repository
- Check the API documentation at `/docs`
- Review the test examples for usage patterns

---

**Built with ❤️ for women's co-living spaces** 