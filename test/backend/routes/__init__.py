from .users import router as users_router
from .matches import router as matches_router
from .rooms import router as rooms_router
from .voice import router as voice_router
from .admin import router as admin_router
from .feedback import router as feedback_router
from .auth import router as auth_router

__all__ = [
    "users_router",
    "matches_router", 
    "rooms_router",
    "voice_router",
    "admin_router",
    "feedback_router",
    "auth_router"
]
 