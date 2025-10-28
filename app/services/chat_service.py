from typing import List, Dict, Any
from app.db.vector_db import VectorDB
from app.db.memory_db import MemoryDB
from app.services.embedding_service import EmbeddingService


class ChatService:
    def __init__(self):
        self.vector_db = VectorDB()
        self.memory_db = MemoryDB()
        self.embedding_service = EmbeddingService()

    def retrieve_relevant_chunks(self, query: str, top_k: int = 3) -> List[str]:
        """Retrieve relevant document chunks using RAG"""
        # Generate query embedding
        query_embedding = self.embedding_service.generate_embedding(query)

        # Query vector database
        results = self.vector_db.query_vectors(query_embedding, top_k=top_k)

        # Extract relevant chunks
        relevant_chunks = []
        if "matches" in results:
            for match in results["matches"]:
                if "metadata" in match and "text" in match["metadata"]:
                    relevant_chunks.append(match["metadata"]["text"])

        return relevant_chunks

    def generate_response(self, user_message: str, chat_history: List[Dict], use_rag: bool = True) -> str:
        """Generate response using RAG or simple logic"""

        if use_rag:
            # Retrieve relevant context
            relevant_chunks = self.retrieve_relevant_chunks(user_message)

            # Build context from retrieved chunks
            context = "\n".join(relevant_chunks) if relevant_chunks else "No relevant documents found."

            # Build conversation history
            history_text = ""
            for msg in chat_history[-4:]:  # Last 4 messages
                role = "User" if msg["role"] == "user" else "Assistant"
                history_text += f"{role}: {msg['content']}\n"

            # Create enhanced prompt
            prompt = f"""Based on the following context and conversation history, provide a helpful response.

Context from documents:
{context}

Conversation History:
{history_text}

User: {user_message}

Assistant: """

            # For now, return simple response - integrate with LLM later
            response = f"I found {len(relevant_chunks)} relevant document sections. "
            if relevant_chunks:
                response += "Based on the documents: " + " ".join(relevant_chunks[:2])
            else:
                response += "How can I help you with your documents?"

            return response
        else:
            # Simple response without RAG
            return "How can I assist you today?"

    def handle_interview_booking(self, booking_data: Dict) -> str:
        """Handle interview booking logic"""
        return f"Interview booked for {booking_data['name']} on {booking_data['date']} at {booking_data['time']}. Confirmation sent to {booking_data['email']}."