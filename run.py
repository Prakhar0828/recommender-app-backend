#!/usr/bin/env python3
"""
Simple script runner for FastAPI application
Run this from the backend directory to start the server
"""

import uvicorn
import os

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    ) 