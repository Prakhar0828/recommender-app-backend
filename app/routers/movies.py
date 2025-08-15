from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text, func, select
from sqlalchemy.orm import selectinload
from typing import List, Optional
from ..database import get_db, Movie
from ..models import (
    MovieSummary, 
    MovieDetail, 
    SearchResponse, 
    RandomResponse,
    ErrorResponse
)

router = APIRouter(prefix="/movies", tags=["Movies"])


@router.get("/search", response_model=SearchResponse)
async def search_movies(
    query: str = Query(..., min_length=1, description="Search term for movie title"),
    limit: int = Query(20, ge=1, le=100, description="Maximum number of results"),
    db: AsyncSession = Depends(get_db)
):
    """
    Search for movies by title (case-insensitive partial match)
    """
    try:
        # Create search query with LIKE for partial matching
        search_query = f"%{query}%"
        
        # Execute search with pagination using ORM
        stmt = select(Movie.id, Movie.title, Movie.genre, Movie.year, Movie.rating, Movie.poster_url).where(
            Movie.title.ilike(search_query)
        ).order_by(Movie.rating.desc(), Movie.year.desc()).limit(limit)
        
        result = await db.execute(stmt)
        movies_data = result.fetchall()
        
        # Get total count for the search
        count_stmt = select(func.count(Movie.id)).where(Movie.title.ilike(search_query))
        count_result = await db.execute(count_stmt)
        total_count = count_result.scalar()
        
        # Convert to MovieSummary objects
        movies = [
            MovieSummary(
                id=row.id,
                title=row.title,
                genre=row.genre,
                year=row.year,
                rating=row.rating,
                poster_url=row.poster_url
            )
            for row in movies_data
        ]
        
        return SearchResponse(
            movies=movies,
            total=total_count,
            query=query,
            limit=limit
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Search failed: {str(e)}"
        )


@router.get("/random/{genre}", response_model=RandomResponse)
async def get_random_movies_by_genre(
    genre: str,
    limit: int = Query(10, ge=1, le=50, description="Number of random movies"),
    db: AsyncSession = Depends(get_db)
):
    """
    Get random movies from a specific genre
    """
    try:
        # Get random movies from specified genre using ORM
        stmt = select(Movie.id, Movie.title, Movie.genre, Movie.year, Movie.rating, Movie.poster_url).where(
            Movie.genre.ilike(genre)
        ).order_by(func.random()).limit(limit)
        
        result = await db.execute(stmt)
        movies_data = result.fetchall()
        
        if not movies_data:
            raise HTTPException(
                status_code=404,
                detail=f"No movies found for genre: {genre}"
            )
        
        # Convert to MovieSummary objects
        movies = [
            MovieSummary(
                id=row.id,
                title=row.title,
                genre=row.genre,
                year=row.year,
                rating=row.rating,
                poster_url=row.poster_url
            )
            for row in movies_data
        ]
        
        return RandomResponse(
            movies=movies,
            genre=genre,
            count=len(movies)
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to get random movies: {str(e)}"
        )


@router.get("/random", response_model=RandomResponse)
async def get_random_movies(
    limit: int = Query(10, ge=1, le=50, description="Number of random movies"),
    db: AsyncSession = Depends(get_db)
):
    """
    Get random movies from any genre
    """
    try:
        # Get random movies from any genre using ORM
        stmt = select(Movie.id, Movie.title, Movie.genre, Movie.year, Movie.rating, Movie.poster_url).order_by(
            func.random()
        ).limit(limit)
        
        result = await db.execute(stmt)
        movies_data = result.fetchall()
        
        if not movies_data:
            raise HTTPException(
                status_code=404,
                detail="No movies found in database"
            )
        
        # Convert to MovieSummary objects
        movies = [
            MovieSummary(
                id=row.id,
                title=row.title,
                genre=row.genre,
                year=row.year,
                rating=row.rating,
                poster_url=row.poster_url
            )
            for row in movies_data
        ]
        
        return RandomResponse(
            movies=movies,
            genre="any",
            count=len(movies)
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to get random movies: {str(e)}"
        )


@router.get("/genres", response_model=List[str])
async def get_genres(db: AsyncSession = Depends(get_db)):
    """
    Get list of all available genres
    """
    try:
        stmt = select(Movie.genre).distinct().order_by(Movie.genre)
        result = await db.execute(stmt)
        genres = [row.genre for row in result.fetchall()]
        
        return genres
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to get genres: {str(e)}"
        )


@router.get("/{movie_id}", response_model=MovieDetail)
async def get_movie_details(
    movie_id: int,
    db: AsyncSession = Depends(get_db)
):
    """
    Get detailed information for a specific movie
    """
    try:
        # Get movie by ID using ORM
        stmt = select(Movie).where(Movie.id == movie_id)
        result = await db.execute(stmt)
        movie_data = result.scalar_one_or_none()
        
        if not movie_data:
            raise HTTPException(
                status_code=404,
                detail=f"Movie with ID {movie_id} not found"
            )
        
        return MovieDetail(
            id=movie_data.id,
            title=movie_data.title,
            genre=movie_data.genre,
            year=movie_data.year,
            rating=movie_data.rating,
            description=movie_data.description,
            poster_url=movie_data.poster_url,
            director=movie_data.director,
            cast=movie_data.cast,
            created_at=movie_data.created_at
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to get movie details: {str(e)}"
        ) 