from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text
from datetime import datetime
from ..database import get_db
from ..models import HealthResponse

router = APIRouter(prefix="/health", tags=["Health"])


@router.get("/", response_model=HealthResponse)
async def health_check(db: AsyncSession = Depends(get_db)):
    """
    Health check endpoint to verify API and database status
    """
    try:
        # Test database connection
        result = await db.execute(text("SELECT 1"))
        await result.fetchone()
        database_status = "healthy"
    except Exception as e:
        database_status = f"unhealthy: {str(e)}"
        raise HTTPException(status_code=503, detail="Database connection failed")

    return HealthResponse(
        status="ok",
        version="1.0.0",
        timestamp=datetime.utcnow(),
        database_status=database_status
    ) 