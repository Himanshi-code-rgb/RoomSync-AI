from pydantic import BaseModel
from typing import Optional

class UserLogin(BaseModel):
    email: str
    password: str

class UserSignup(BaseModel):
    name: str
    email: str
    password: str
    phone: Optional[str] = None

class Token(BaseModel):
    access_token: str
    token_type: str
    user_id: int
    user_email: str
    user_name: str

class TokenData(BaseModel):
    email: Optional[str] = None 