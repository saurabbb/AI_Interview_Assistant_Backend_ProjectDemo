from pydantic import BaseModel
from typing import Optional
from enum import Enum

class ChunkingStrategy(str, Enum):
    FIXED_SIZE = "fixed_size"
    SENTENCE_AWARE = "sentence_aware"

class DocumentUploadRequest(BaseModel):
    chunking_strategy: ChunkingStrategy = ChunkingStrategy.FIXED_SIZE

class DocumentUploadResponse(BaseModel):
    document_id: str
    filename: str
    file_type: str
    total_chunks: int
    chunking_strategy: str
    status: str

class DocumentProcessResponse(BaseModel):
    message: str
    document_id: str
    total_chunks: int