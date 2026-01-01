"""
Authentication schemas for request/response validation
"""
from pydantic import BaseModel, EmailStr
from datetime import datetime


class SignupInput(BaseModel):
    """Signup request schema"""
    email: EmailStr
    password: str


class LoginInput(BaseModel):
    """Login request schema"""
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    """User response schema"""
    id: str
    email: str


class AuthSession(BaseModel):
    """Authentication session response"""
    user: UserResponse
    token: str
    expiresAt: datetime
