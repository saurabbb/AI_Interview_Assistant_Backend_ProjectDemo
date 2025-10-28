from fastapi import APIRouter, UploadFile, File, Form, HTTPException, BackgroundTasks
import os
import uuid
from typing import Optional
from app.schemas.document import (
    DocumentUploadResponse,
    DocumentProcessResponse,
    ChunkingStrategy
)
from app.services.document_service import DocumentService
import aiofiles

router = APIRouter()
document_service = DocumentService()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/upload", response_model=DocumentUploadResponse)
async def upload_document(
        background_tasks: BackgroundTasks,
        file: UploadFile = File(...),
        chunking_strategy: ChunkingStrategy = Form(ChunkingStrategy.FIXED_SIZE)
):
    """Upload and process document"""

    # Validate file type
    if not file.filename.endswith(('.pdf', '.txt')):
        raise HTTPException(400, "Only PDF and TXT files are supported")

    # Generate unique document ID
    document_id = str(uuid.uuid4())
    file_extension = file.filename.split('.')[-1]
    filename = f"{document_id}.{file_extension}"
    file_path = os.path.join(UPLOAD_DIR, filename)

    # Save file
    async with aiofiles.open(file_path, 'wb') as f:
        content = await file.read()
        await f.write(content)

    # Process document in background
    background_tasks.add_task(
        process_document_background,
        file_path,
        file_extension,
        chunking_strategy.value,
        document_id
    )

    return DocumentUploadResponse(
        document_id=document_id,
        filename=file.filename,
        file_type=file_extension,
        total_chunks=0,  # Will be updated after processing
        chunking_strategy=chunking_strategy.value,
        status="processing"
    )


async def process_document_background(
        file_path: str,
        file_type: str,
        chunking_strategy: str,
        document_id: str
):
    """Background task to process document"""
    try:
        result = await document_service.process_document(
            file_path, file_type, chunking_strategy
        )
        print(f"Document {document_id} processed: {result}")
    except Exception as e:
        print(f"Error processing document {document_id}: {str(e)}")


@router.get("/status/{document_id}")
async def get_processing_status(document_id: str):
    """Get document processing status"""
    # For now, return mock status - implement real tracking later
    return {"document_id": document_id, "status": "completed"}