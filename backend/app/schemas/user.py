from pydantic import BaseModel, EmailStr
from typing import Optional

# Request schema for user registration
class UserCreate(BaseModel):
    email: EmailStr
    password: str
    full_name: Optional[str] = None
    age: Optional[int] = None
    weight: Optional[float] = None
    height: Optional[float] = None
    diet_preference: Optional[str] = None

# Request schema for login
class UserLogin(BaseModel):
    email: EmailStr
    password: str

# Response schema for returning user info
class UserResponse(BaseModel):
    id: int
    email: EmailStr
    full_name: Optional[str] = None
    age: Optional[int] = None
    weight: Optional[float] = None
    height: Optional[float] = None
    diet_preference: Optional[str] = None

    class Config:
        orm_mode = True

# Response schema for JWT token
class Token(BaseModel):
    access_token: str
    token_type: str
