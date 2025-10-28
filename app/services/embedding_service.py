import numpy as np
from app.core.config import settings
from typing import List


class EmbeddingService:
    def __init__(self):
        # Simple embeddings without external dependencies
        pass

    def generate_embedding(self, text: str) -> List[float]:
        """Generate simple dummy embeddings"""
        # Create deterministic dummy embeddings based on text length
        import hashlib
        seed = int(hashlib.md5(text.encode()).hexdigest()[:8], 16)
        np.random.seed(seed)
        return np.random.rand(384).tolist()

    def generate_embeddings_batch(self, texts: List[str]) -> List[List[float]]:
        """Generate embeddings for multiple texts"""
        return [self.generate_embedding(text) for text in texts]