from fastapi import FastAPI
from app.core.config import settings
from app.api import document_api, chat_api

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION
)

# Include routers
app.include_router(document_api.router, prefix="/api/v1/documents", tags=["documents"])
app.include_router(chat_api.router, prefix="/api/v1/chat", tags=["chat"])

@app.get("/")
async def root():
    return {"message": "DocuChat AI API is running"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}