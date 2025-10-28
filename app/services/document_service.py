import uuid
import os
from typing import List, Dict
from app.utils.file_processor import FileProcessor
from app.utils.chunking import ChunkingStrategies
from app.services.embedding_service import EmbeddingService
from app.db.vector_db import VectorDB


class DocumentService:
    def __init__(self):
        self.file_processor = FileProcessor()
        self.chunking_strategies = ChunkingStrategies()
        self.embedding_service = EmbeddingService()
        self.vector_db = VectorDB()

    def process_document(self, file_path: str, file_type: str, chunking_strategy: str = "fixed_size") -> Dict:
        """Process document: extract, chunk, embed, store"""

        # Extract text
        text = self.file_processor.extract_text(file_path, file_type)

        # Chunk text
        chunks = self.chunking_strategies.chunk_text(text, chunking_strategy)

        # Generate embeddings
        embeddings = self.embedding_service.generate_embeddings_batch(chunks)

        # Prepare vectors for storage
        vectors = []
        for i, (chunk, embedding) in enumerate(zip(chunks, embeddings)):
            vector_id = str(uuid.uuid4())
            vectors.append({
                "id": vector_id,
                "values": embedding,
                "metadata": {
                    "chunk_index": i,
                    "text": chunk,
                    "chunking_strategy": chunking_strategy,
                    "file_type": file_type
                }
            })

        # Store in vector database
        self.vector_db.upsert_vectors(vectors)

        return {
            "total_chunks": len(chunks),
            "chunking_strategy": chunking_strategy,
            "file_type": file_type
        }