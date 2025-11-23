#!/bin/bash

echo "🧪 Running Nova1 Backend Tests..."

# Activate virtual environment and run tests
source .venv/bin/activate

# Install dependencies if needed
pip install -r requirements.txt

# Run tests with coverage
echo "🔍 Running tests..."
python -m pytest tests/ -v --tb=short

echo "✅ Tests completed!"
