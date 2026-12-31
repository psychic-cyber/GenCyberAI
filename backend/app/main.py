
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.app.core.config import settings
from backend.app.database.init_db import init_db

from backend.app.api.labs import router as labs_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Initialize application resources on startup."""
    init_db()
    yield


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description=(
        "GenCyberAI: Automated Cyber Range Platform "
        "for Dynamic Vulnerability Injection and "
        "AI-Driven Threat Simulation"
    ),
    lifespan=lifespan,
)

# Development frontend origins only.
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:8000",
        "http://localhost:8000",
    ],
    allow_credentials=False,
    allow_methods=["GET", "POST", "PATCH", "DELETE"],
    allow_headers=["Content-Type"],
)

app.include_router(labs_router)

@app.get("/", tags=["System"])
def root():
    """Return basic application information."""
    return {
        "application": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "status": "running",
        "message": "Welcome to GenCyberAI API",
    }


@app.get("/api/health", tags=["System"])
def health_check():
    """Return application health status."""
    return {
        "status": "healthy",
        "application": settings.APP_NAME,
        "version": settings.APP_VERSION,
    }
