from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from .database import engine, get_db
from .models import User, Room, Match, Feedback
from .routes import (
    users_router, matches_router, rooms_router, 
    voice_router, admin_router, feedback_router, auth_router
)

# Create database tables
User.metadata.create_all(bind=engine)
Room.metadata.create_all(bind=engine)
Match.metadata.create_all(bind=engine)
Feedback.metadata.create_all(bind=engine)

# Create FastAPI app
app = FastAPI(
    title="AI-Powered Roommate Matching System",
    description="A production-ready backend system for matching women in co-living spaces using ML and voice AI",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify actual origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth_router)
app.include_router(users_router)
app.include_router(matches_router)
app.include_router(rooms_router)
app.include_router(voice_router)
app.include_router(admin_router)
app.include_router(feedback_router)

@app.get("/")
def read_root():
    """Root endpoint with API information"""
    return {
        "message": "AI-Powered Roommate Matching System API",
        "version": "1.0.0",
        "docs": "/docs",
        "endpoints": {
            "users": "/users",
            "matches": "/matches", 
            "rooms": "/rooms",
            "voice": "/voice",
            "admin": "/admin",
            "feedback": "/feedback"
        }
    }

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "roommate-matching-api"}

@app.get("/database-status")
def database_status(db: Session = Depends(get_db)):
    """Check database connection and table status"""
    try:
        # Test database connection
        user_count = db.query(User).count()
        room_count = db.query(Room).count()
        match_count = db.query(Match).count()
        feedback_count = db.query(Feedback).count()
        
        return {
            "status": "connected",
            "tables": {
                "users": user_count,
                "rooms": room_count,
                "matches": match_count,
                "feedback": feedback_count
            }
        }
    except Exception as e:
        return {
            "status": "error",
            "error": str(e)
        }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000) 