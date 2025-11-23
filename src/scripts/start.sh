#!/bin/bash

echo "🚀 Starting Nova1 FastAPI Backend Setup..."

# Check if Docker is running
if ! docker info > /dev/null 2>&1; then
    echo "❌ Docker is not running. Please start Docker and try again."
    exit 1
fi

echo "✅ Docker is running"

# Build and start services
echo "🔨 Building and starting services..."
docker-compose up --build -d

# Wait for database to be ready
echo "⏳ Waiting for database to be ready..."
sleep 10

# Check if services are running
if docker-compose ps | grep -q "Up"; then
    echo "✅ Services are running successfully!"
    echo ""
    echo "🌐 API Documentation available at:"
    echo "   - Interactive docs: http://localhost:8000/docs"
    echo "   - Alternative docs: http://localhost:8000/redoc"
    echo ""
    echo "🔍 API Endpoints:"
    echo "   - Health check: http://localhost:8000/api/v1/health"
    echo "   - Create user: POST http://localhost:8000/api/v1/users/"
    echo "   - Get user: GET http://localhost:8000/api/v1/users/{user_id}"
    echo ""
    echo "📊 View logs with: docker-compose logs -f web"
    echo "🛑 Stop services with: docker-compose down"
else
    echo "❌ Failed to start services. Check logs with: docker-compose logs"
    exit 1
fi
