from fastapi import APIRouter, HTTPException
import uuid
from app.schemas.chat import (
    ChatRequest,
    ChatResponse,
    InterviewBookingRequest,
    InterviewBookingResponse
)
from app.services.chat_service import ChatService
from app.db.memory_db import MemoryDB

router = APIRouter()
chat_service = ChatService()
memory_db = MemoryDB()


@router.post("/message", response_model=ChatResponse)
async def send_chat_message(request: ChatRequest):
    """Send a chat message with RAG support"""

    # Generate or use session ID
    session_id = request.session_id or str(uuid.uuid4())

    # Get chat history
    chat_history = memory_db.get_chat_history(session_id)

    # Add user message to history
    chat_history.append({"role": "user", "content": request.message})

    # Generate response
    response = chat_service.generate_response(
        request.message,
        chat_history,
        request.use_rag
    )

    # Add assistant response to history
    chat_history.append({"role": "assistant", "content": response})

    # Store updated history
    memory_db.store_chat_history(session_id, chat_history)

    return ChatResponse(
        response=response,
        session_id=session_id,
        sources=["document_chunks"] if request.use_rag else []
    )


@router.post("/book-interview", response_model=InterviewBookingResponse)
async def book_interview(booking: InterviewBookingRequest):
    """Book an interview"""

    booking_data = booking.dict()
    confirmation = chat_service.handle_interview_booking(booking_data)

    # Here you would typically save to database
    # For now, return confirmation

    return InterviewBookingResponse(
        booking_id=str(uuid.uuid4()),
        name=booking.name,
        email=booking.email,
        date=booking.date,
        time=booking.time,
        status="confirmed"
    )


@router.get("/history/{session_id}")
async def get_chat_history(session_id: str):
    """Get chat history for a session"""
    history = memory_db.get_chat_history(session_id)
    return {"session_id": session_id, "history": history}


@router.delete("/history/{session_id}")
async def clear_chat_history(session_id: str):
    """Clear chat history for a session"""
    memory_db.clear_chat_history(session_id)
    return {"message": "Chat history cleared"}