import pinecone
from app.core.config import settings
from typing import List, Dict, Any


class VectorDB:
    def __init__(self):
        self.index = None
        self.initialized = False
        self.init_pinecone()

    def init_pinecone(self):
        """Initialize Pinecone only if API key is available"""
        if not settings.PINECONE_API_KEY:
            print("Warning: PINECONE_API_KEY not set. Using mock vector DB.")
            return

        try:
            pinecone.init(
                api_key=settings.PINECONE_API_KEY,
                environment=settings.PINECONE_ENVIRONMENT
            )

            if settings.PINECONE_INDEX_NAME not in pinecone.list_indexes():
                pinecone.create_index(
                    name=settings.PINECONE_INDEX_NAME,
                    dimension=384,
                    metric="cosine"
                )

            self.index = pinecone.Index(settings.PINECONE_INDEX_NAME)
            self.initialized = True
            print("Pinecone initialized successfully")
        except Exception as e:
            print(f"Pinecone initialization failed: {e}. Using mock mode.")

    def upsert_vectors(self, vectors: List[Dict]):
        """Store vectors - mock if Pinecone not available"""
        if self.initialized and self.index:
            self.index.upsert(vectors=vectors)
        else:
            print(f"Mock: Stored {len(vectors)} vectors")

    def query_vectors(self, vector: List[float], top_k: int = 5):
        """Query vectors - mock if Pinecone not available"""
        if self.initialized and self.index:
            return self.index.query(vector=vector, top_k=top_k, include_metadata=True)
        else:
            print(f"Mock: Querying {top_k} vectors")
            return {"matches": []}