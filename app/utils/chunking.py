from typing import List


class ChunkingStrategies:
    @staticmethod
    def fixed_size_chunking(text: str, chunk_size: int = 512, overlap: int = 50) -> List[str]:
        """Split text into fixed-size chunks with overlap"""
        chunks = []
        start = 0

        while start < len(text):
            end = start + chunk_size
            chunk = text[start:end]
            chunks.append(chunk)
            start = end - overlap

            if start >= len(text):
                break

        return chunks

    @staticmethod
    def sentence_aware_chunking(text: str, sentences_per_chunk: int = 5) -> List[str]:
        """Split text into chunks based on sentences"""
        import re

        # Split text into sentences (simple approach)
        sentences = re.split(r'[.!?]+', text)
        sentences = [s.strip() for s in sentences if s.strip()]

        chunks = []
        for i in range(0, len(sentences), sentences_per_chunk):
            chunk = ' '.join(sentences[i:i + sentences_per_chunk])
            chunks.append(chunk)

        return chunks

    def chunk_text(self, text: str, strategy: str, **kwargs) -> List[str]:
        """Apply selected chunking strategy"""
        if strategy == "fixed_size":
            return self.fixed_size_chunking(text, **kwargs)
        elif strategy == "sentence_aware":
            return self.sentence_aware_chunking(text, **kwargs)
        else:
            raise ValueError(f"Unknown chunking strategy: {strategy}")