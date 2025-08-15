import os
import sqlite3
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy import Column, Integer, String, Float, Text, DateTime, Index
from sqlalchemy.sql import func
from typing import AsyncGenerator
import asyncio
from contextlib import asynccontextmanager

# Database configuration
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///./movies.db")
SYNC_DATABASE_URL = os.getenv("SYNC_DATABASE_URL", "sqlite:///./movies.db")

# Create async engine
engine = create_async_engine(
    DATABASE_URL,
    echo=False,  # Set to True for SQL query logging
    future=True
)

# Create sync engine for seeding
sync_engine = None

# Session factory
async_session = sessionmaker(
    engine, class_=AsyncSession, expire_on_commit=False
)

Base = declarative_base()


class Movie(Base):
    """SQLAlchemy model for movies table"""
    __tablename__ = "movies"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False, index=True)
    genre = Column(String(100), nullable=False, index=True)
    year = Column(Integer, nullable=False, index=True)
    rating = Column(Float, nullable=False)
    description = Column(Text, nullable=False)
    poster_url = Column(String(500), nullable=True)
    director = Column(String(255), nullable=True)
    cast = Column(String(500), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Create indexes for better performance
    __table_args__ = (
        Index('idx_movies_title', 'title'),
        Index('idx_movies_genre', 'genre'),
        Index('idx_movies_year', 'year'),
        Index('idx_movies_rating', 'rating'),
    )


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """Dependency to get database session"""
    async with async_session() as session:
        try:
            yield session
        finally:
            await session.close()


async def init_db():
    """Initialize database tables"""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def close_db():
    """Close database connections"""
    await engine.dispose()


def get_sync_connection():
    """Get synchronous database connection for seeding"""
    global sync_engine
    if sync_engine is None:
        sync_engine = sqlite3.connect(SYNC_DATABASE_URL.replace("sqlite:///", ""))
    return sync_engine


def close_sync_connection():
    """Close synchronous database connection"""
    global sync_engine
    if sync_engine:
        sync_engine.close()
        sync_engine = None


@asynccontextmanager
async def lifespan(app):
    """Application lifespan manager"""
    # Startup
    await init_db()
    yield
    # Shutdown
    await close_db() 