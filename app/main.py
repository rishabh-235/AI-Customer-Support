# It initializes the application and registers the routes. As the application grows, 
# it should not become a place for implementing agent logic, RAG pipelines or business operations.

from fastapi import FastAPI

from app.api.routes.chat import router as chat_router
from app.api.routes.health import router as health_router

app = FastAPI(
    title = "AI Cutomer Support API",
    description = "Agenctic AI Cutomer Support Application",
    version = "0.1.0"
)

app.include_router(chat_router)
app.include_router(health_router)