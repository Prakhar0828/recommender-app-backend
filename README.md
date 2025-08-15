# 🎬 Movie Recommendation API - Backend

A clean, modular FastAPI backend for movie recommendations and search functionality.

## 🏗️ Architecture

- **FastAPI**: Modern, fast web framework for building APIs
- **SQLAlchemy**: SQL toolkit and ORM for database operations
- **SQLite**: Lightweight, serverless database
- **Pydantic**: Data validation using Python type annotations
- **Async/Await**: Full async support for better performance

## 📁 Project Structure

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application entry point
│   ├── models.py            # Pydantic data models
│   ├── database.py          # Database connection and models
│   ├── routers/
│   │   ├── __init__.py
│   │   ├── health.py        # Health check endpoints
│   │   └── movies.py        # Movie-related endpoints
│   └── utils/
│       ├── __init__.py
│       └── seed_data.py     # Database seeding script
├── requirements.txt          # Python dependencies
├── run.py                   # Development server runner
├── run_seed.py             # Database seeding runner
├── env.example             # Environment variables template
└── README.md               # This file
```

## 🚀 Quick Start

### 1. Install Dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 2. Set Up Environment (Optional)

```bash
cp env.example .env
# Edit .env with your configuration
```

### 3. Seed the Database

```bash
python run_seed.py
```

This will create the database and populate it with 80+ sample movies across 8 genres.

### 4. Start the Development Server

```bash
python run.py
```

The API will be available at `http://localhost:8000`

## 📚 API Documentation

Once the server is running, you can access:

- **Interactive API Docs**: `http://localhost:8000/docs` (Swagger UI)
- **Alternative Docs**: `http://localhost:8000/redoc` (ReDoc)
- **Health Check**: `http://localhost:8000/api/v1/health`

## 🔌 API Endpoints

### Base URL: `/api/v1`

#### Health Check
- `GET /health` - API and database status

#### Movies
- `GET /movies/search?query={search_term}&limit={limit}` - Search movies by title
- `GET /movies/random/{genre}?limit={limit}` - Random movies from specific genre
- `GET /movies/random?limit={limit}` - Random movies from any genre
- `GET /movies/{movie_id}` - Get movie details by ID
- `GET /genres` - List all available genres

## 🗄️ Database Schema

```sql
CREATE TABLE movies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title VARCHAR(255) NOT NULL,
    genre VARCHAR(100) NOT NULL,
    year INTEGER NOT NULL,
    rating DECIMAL(3,1) NOT NULL,
    description TEXT NOT NULL,
    poster_url VARCHAR(500),
    director VARCHAR(255),
    cast VARCHAR(500),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Indexes
- `idx_movies_title` - For fast title searches
- `idx_movies_genre` - For genre filtering
- `idx_movies_year` - For year-based queries
- `idx_movies_rating` - For rating-based sorting

## 🎯 Features

### ✅ Implemented
- **RESTful API** with proper HTTP status codes
- **Async database operations** for better performance
- **Input validation** using Pydantic models
- **Error handling** with structured error responses
- **CORS support** for frontend integration
- **Database indexing** for optimal query performance
- **Health monitoring** with database connectivity checks

### 🔄 Ready for Extension
- **Authentication & Authorization**
- **Rate limiting**
- **Caching layer**
- **Advanced search filters**
- **User preferences**
- **Movie ratings and reviews**

## 🧪 Testing

### Manual Testing
Use the interactive API docs at `/docs` to test endpoints manually.

### API Testing with curl

```bash
# Health check
curl http://localhost:8000/api/v1/health

# Search movies
curl "http://localhost:8000/api/v1/movies/search?query=matrix&limit=5"

# Random movies by genre
curl "http://localhost:8000/api/v1/movies/random/Action?limit=3"

# Get movie details
curl http://localhost:8000/api/v1/movies/1

# Get all genres
curl http://localhost:8000/api/v1/genres
```

## 🚀 Deployment

### Local Development
```bash
python run.py
```

### Production
```bash
# Set environment
export ENVIRONMENT=production

# Run with uvicorn
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### Docker (Future Enhancement)
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## 🔧 Configuration

### Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `ENVIRONMENT` | `development` | Application environment |
| `DATABASE_URL` | `sqlite+aiosqlite:///./movies.db` | Async database URL |
| `SYNC_DATABASE_URL` | `sqlite:///./movies.db` | Sync database URL |
| `HOST` | `0.0.0.0` | Server host |
| `PORT` | `8000` | Server port |

### CORS Configuration
The API is configured to allow requests from:
- `http://localhost:8501` (Streamlit local development)
- `https://movie-app.streamlit.app` (Streamlit Cloud)
- `http://localhost:3000` (Alternative frontend)
- `http://localhost:8000` (FastAPI docs)

## 📊 Sample Data

The seeding script includes 80+ popular movies across 8 genres:

- **Action**: The Matrix, Mad Max: Fury Road, John Wick, Mission: Impossible, Black Panther
- **Comedy**: The Hangover, Superbad, Bridesmaids, Deadpool, Shaun of the Dead
- **Drama**: The Shawshank Redemption, Forrest Gump, The Green Mile, Schindler's List, 12 Angry Men
- **Sci-Fi**: Inception, Interstellar, Blade Runner 2049, Arrival, Ex Machina
- **Horror**: The Shining, Hereditary, Get Out, A Quiet Place, The Babadook
- **Romance**: The Notebook, La La Land, 500 Days of Summer, Eternal Sunshine, Before Sunrise
- **Thriller**: Gone Girl, Prisoners, Zodiac, The Silence of the Lambs, Se7en
- **Animation**: Spirited Away, Spider-Man: Into the Spider-Verse, Coco, WALL-E, The Lion King

## 🐛 Troubleshooting

### Common Issues

1. **Database not found**
   ```bash
   python run_seed.py
   ```

2. **Port already in use**
   ```bash
   # Kill process on port 8000
   lsof -ti:8000 | xargs kill -9
   ```

3. **Import errors**
   ```bash
   # Ensure you're in the backend directory
   cd backend
   python run.py
   ```

### Logs
Check the console output for detailed error messages and API request logs.

## 🤝 Contributing

1. Follow the existing code structure
2. Add proper error handling
3. Include docstrings for new functions
4. Test your changes with the API docs

## 📝 License

This project is part of the Movie Recommendation App MVP.

---

**Happy coding! 🎬✨** 