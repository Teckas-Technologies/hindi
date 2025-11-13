from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import datetime


# User schemas
class UserBase(BaseModel):
    email: EmailStr
    name: Optional[str] = None


class UserCreate(UserBase):
    password: str = Field(..., min_length=6)


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: str
    email: str
    name: Optional[str]
    subscriptionTier: str
    wordsUsedThisMonth: int
    createdAt: Optional[str]

    class Config:
        from_attributes = True


class TokenResponse(BaseModel):
    user: UserResponse
    token: str


# Grammar check schemas
class GrammarCheckRequest(BaseModel):
    text: str
    language: str = "hindi"


class GrammarError(BaseModel):
    id: str
    type: str  # grammar, spelling, style
    message: str
    offset: int
    length: int
    suggestions: List[str]
    rule: Optional[str] = None
    explanation: Optional[str] = None


class GrammarCheckResponse(BaseModel):
    errors: List[GrammarError]
    wordCount: int
    processingTime: float


# Transliteration schemas
class TransliterationRequest(BaseModel):
    text: str
    from_lang: str = Field(default="roman", alias="from")
    to_lang: str = Field(default="devanagari", alias="to")


class TransliterationResponse(BaseModel):
    transliterated: str
    alternatives: Optional[List[str]] = None


# Document schemas
class DocumentCreate(BaseModel):
    title: str
    content: str


class DocumentUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None


class DocumentResponse(BaseModel):
    id: str
    userId: str
    title: str
    content: str
    wordCount: int
    createdAt: Optional[str]
    updatedAt: Optional[str]

    class Config:
        from_attributes = True


# Subscription schemas
class SubscriptionCheckout(BaseModel):
    plan: str  # pro, premium


class SubscriptionResponse(BaseModel):
    id: str
    userId: str
    plan: str
    status: str
    startedAt: Optional[str]
    expiresAt: Optional[str]

    class Config:
        from_attributes = True


# API Response wrapper
class ApiResponse(BaseModel):
    success: bool
    data: Optional[dict] = None
    error: Optional[str] = None
    message: Optional[str] = None
