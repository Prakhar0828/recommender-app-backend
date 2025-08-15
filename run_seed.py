#!/usr/bin/env python3
"""
Simple script runner for database seeding
Run this from the backend directory to populate the database
"""

import sys
import os

# Add the app directory to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'app'))

from app.utils.seed_data import main

if __name__ == "__main__":
    main() 