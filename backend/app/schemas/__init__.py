"""
Pydantic Schemas for Request/Response Validation
"""
from pydantic import BaseModel, EmailStr, Field, validator
from typing import Optional
from datetime import datetime
from enum import Enum


class UserRole(str, Enum):
    """User role enumeration"""
    USER = "user"
    RECRUITER = "recruiter"
    ADMIN = "admin"


# Health Check Schema
class HealthCheckResponse(BaseModel):
    """Health check response"""
    status: str
    app: str
    version: str
    https: bool


# User Schemas
class UserBase(BaseModel):
    """Base user schema"""
    email: EmailStr
    mobile: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None


class UserCreate(UserBase):
    """User registration schema"""
    password: str = Field(..., min_length=8, max_length=128)
    
    @validator('password')
    def validate_password(cls, v):
        """Validate password strength"""
        if not any(c.isupper() for c in v):
            raise ValueError('Password must contain at least one uppercase letter')
        if not any(c.islower() for c in v):
            raise ValueError('Password must contain at least one lowercase letter')
        if not any(c.isdigit() for c in v):
            raise ValueError('Password must contain at least one digit')
        if not any(c in '!@#$%^&*()_+-=[]{}|;:,.<>?' for c in v):
            raise ValueError('Password must contain at least one special character')
        return v


class UserLogin(BaseModel):
    """User login schema"""
    email: EmailStr
    password: str


class UserResponse(UserBase):
    """User response schema"""
    id: int
    role: UserRole
    is_verified: bool
    is_active: bool
    headline: Optional[str] = None
    location: Optional[str] = None
    profile_picture: Optional[str] = None
    created_at: datetime
    
    class Config:
        from_attributes = True


class UserUpdate(BaseModel):
    """User update schema"""
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    headline: Optional[str] = None
    location: Optional[str] = None
    bio: Optional[str] = None
    mobile: Optional[str] = None


# Token Schemas
class Token(BaseModel):
    """JWT token response"""
    access_token: str
    token_type: str = "bearer"
    expires_in: int


class TokenData(BaseModel):
    """Token payload data"""
    user_id: int
    email: str
    role: UserRole


# OTP Schemas
class OTPRequest(BaseModel):
    """OTP request schema"""
    email: Optional[EmailStr] = None
    mobile: Optional[str] = None
    otp_type: str = "verification"


class OTPVerify(BaseModel):
    """OTP verification schema"""
    email: Optional[EmailStr] = None
    mobile: Optional[str] = None
    otp_code: str = Field(..., min_length=6, max_length=6)


class OTPResponse(BaseModel):
    """OTP response schema"""
    message: str
    expires_in: int


# Error Schemas
class ErrorResponse(BaseModel):
    """Error response schema"""
    detail: str
    message: Optional[str] = None


class ValidationError(BaseModel):
    """Validation error schema"""
    field: str
    message: str


# Success Schemas
class SuccessResponse(BaseModel):
    """Generic success response"""
    message: str
    data: Optional[dict] = None
