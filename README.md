# Nova1 FastAPI Backend

A scalable FastAPI backend service with PostgreSQL, designed for enterprise growth with a modular structure.

## Features
- **FastAPI** for high-performance APIs with automatic OpenAPI documentation
- **PostgreSQL** database with async SQLAlchemy integration
- **Docker** containerization for easy deployment
- **Modular architecture** for scalability and maintenance
- **Comprehensive testing** with pytest
- **Type safety** with Pydantic schemas
- **CORS middleware** for web client integration

## Project Structure
```
nova1/
├── src/
│   ├── api/routes/          # API route definitions
│   ├── configs/             # Configuration files
│   ├── models/              # SQLAlchemy database models
│   ├── repository/          # Database access layer
│   ├── schemas/             # Pydantic schemas for validation
│   ├── services/            # Business logic layer
│   ├── utils/               # Utility functions
│   ├── scripts/             # Database and deployment scripts
│   └── main.py              # FastAPI application entry point
├── test/                    # Test cases
├── requirements.txt         # Python dependencies
├── docker-compose.yml       # Docker services configuration
└── Dockerfile               # Container build instructions
```

## Quick Start

### 1. Local Development
```bash
# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy environment variables
cp .env.example .env

# Run the development server
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

### 2. Docker Development
```bash
# Start all services (database + API)
docker-compose up -d

# View logs
docker-compose logs -f web
```

### 3. Running Tests
```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=.
```

## API Documentation
Once the server is running, visit:
- **Interactive API docs**: http://localhost:8000/docs
- **Alternative docs**: http://localhost:8000/redoc

## Available Endpoints
- `GET /api/v1/health` - Health check endpoint
- `POST /api/v1/users/` - Create a new user
- `GET /api/v1/users/{user_id}` - Get user by ID

## Database
The project uses PostgreSQL with async SQLAlchemy. Database configuration is managed through environment variables.

## Contributing
1. Follow the existing code structure
2. Add tests for new features
3. Use type hints throughout
4. Run tests before committing
