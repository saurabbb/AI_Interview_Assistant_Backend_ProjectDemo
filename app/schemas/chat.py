from pydantic import BaseModel, EmailStr
from typing import List, Optional
from datetime import datetime

class ChatMessage(BaseModel):
    role: str  # user or assistant
    content: str
    timestamp: Optional[datetime] = None

class ChatRequest(BaseModel):
    message: str
    session_id: Optional[str] = None
    use_rag: bool = True

class ChatResponse(BaseModel):
    response: str
    session_id: str
    sources: List[str] = []

class InterviewBookingRequest(BaseModel):
    name: str
    email: EmailStr
    date: str  # YYYY-MM-DD
    time: str  # HH:MM

class InterviewBookingResponse(BaseModel):
    booking_id: str
    name: str
    email: str
    date: str
    time: str
    status: str