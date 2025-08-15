from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
import os
from .database import lifespan
from .routers import health, movies

# Environment configuration
ENVIRONMENT = os.getenv("ENVIRONMENT", "development")
DEBUG = ENVIRONMENT == "development"

# Create FastAPI app with lifespan management
app = FastAPI(
    title="Movie Recommendation API",
    description="A simple API for movie recommendations and search",
    version="1.0.0",
    debug=DEBUG,
    lifespan=lifespan
)

# CORS middleware configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:8501",  # Streamlit local development
        "https://movie-app.streamlit.app",  # Streamlit Cloud
        "http://localhost:3000",  # Alternative frontend
        "http://localhost:8000",  # FastAPI docs
        "https://*.onrender.com",  # Render deployment
        "https://*.render.com",    # Render domains
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global exception handler
@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """Handle unexpected errors gracefully"""
    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal Server Error",
            "message": "An unexpected error occurred",
            "status_code": 500
        }
    )

# Include routers
app.include_router(health.router, prefix="/api/v1")
app.include_router(movies.router, prefix="/api/v1")

# Root endpoint
@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "message": "Movie Recommendation API",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/api/v1/health"
    }

# Health check endpoint (alternative to router)
@app.get("/health")
async def health_check():
    """Simple health check"""
    return {"status": "ok", "version": "1.0.0"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=DEBUG,
        log_level="info"
    ) 