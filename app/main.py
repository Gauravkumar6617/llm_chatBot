from fastapi import FastAPI 
from app.router import chat
from app.config import settings
app = FastAPI(
    title=settings.APP_NAME,
    description="A simple LLM chatbot built with FastAPI and Anthropic Claude.",
    version="1.0.0",
    docs_url="/docs",       # Swagger UI at http://localhost:8000/docs
    redoc_url="/redoc"      # ReDoc UI at http://localhost:8000/redoc
)

# Register the chat router
# All routes from routers/chat.py are now active
app.include_router(chat.router)


# Health check - good practice for every API
@app.get("/health", tags=["Health"])
async def health():
    """Check if the API is running."""
    return {
        "status": "ok",
        "app": settings.APP_NAME,
        "model": settings.MODEL_NAME
    }
