import redis
import json
from app.core.config import settings


class MemoryDB:
    def __init__(self):
        self.redis_client = redis.from_url(settings.REDIS_URL)

    def store_chat_history(self, session_id, messages):
        self.redis_client.setex(
            f"chat_session:{session_id}",
            3600,  # 1 hour expiry
            json.dumps(messages)
        )

    def get_chat_history(self, session_id):
        data = self.redis_client.get(f"chat_session:{session_id}")
        return json.loads(data) if data else []

    def clear_chat_history(self, session_id):
        self.redis_client.delete(f"chat_session:{session_id}")