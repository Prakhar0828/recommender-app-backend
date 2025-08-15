from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class MovieSummary(BaseModel):
    """Summary movie information for list views"""
    id: int
    title: str
    genre: str
    year: int
    rating: float = Field(ge=0.0, le=10.0)
    poster_url: Optional[str] = None

    class Config:
        from_attributes = True


class MovieDetail(BaseModel):
    """Detailed movie information for individual views"""
    id: int
    title: str
    genre: str
    year: int
    rating: float = Field(ge=0.0, le=10.0)
    description: str
    poster_url: Optional[str] = None
    director: Optional[str] = None
    cast: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True


class MovieCreate(BaseModel):
    """Model for creating new movies (admin use)"""
    title: str = Field(min_length=1, max_length=255)
    genre: str = Field(min_length=1, max_length=100)
    year: int = Field(ge=1900, le=2030)
    rating: float = Field(ge=0.0, le=10.0)
    description: str = Field(min_length=10)
    poster_url: Optional[str] = None
    director: Optional[str] = None
    cast: Optional[str] = None


class SearchResponse(BaseModel):
    """Response wrapper for search results"""
    movies: List[MovieSummary]
    total: int
    query: str
    limit: int


class RandomResponse(BaseModel):
    """Response wrapper for random movie results"""
    movies: List[MovieSummary]
    genre: str
    count: int


class ErrorResponse(BaseModel):
    """Standard error response format"""
    error: str
    message: str
    status_code: int
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class HealthResponse(BaseModel):
    """Health check response"""
    status: str
    version: str
    timestamp: datetime
    database_status: str 