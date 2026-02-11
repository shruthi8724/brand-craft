#!/bin/bash

echo "🚀 Starting BrandCraft Application..."
echo ""

# Check if .env exists
if [ ! -f "backend/.env" ]; then
    echo "⚠️  Warning: .env file not found!"
    echo "Please copy .env.example to .env and add your API keys"
    echo ""
    echo "Run: cp backend/.env.example backend/.env"
    echo "Then edit backend/.env with your API keys"
    exit 1
fi

# Check if virtual environment exists
if [ ! -d "backend/venv" ]; then
    echo "📦 Creating virtual environment..."
    cd backend
    python3 -m venv venv
    cd ..
fi

# Activate virtual environment and install dependencies
echo "📚 Installing dependencies..."
cd backend

# Activate based on OS
if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" ]]; then
    source venv/Scripts/activate
else
    source venv/bin/activate
fi

pip install -r requirements.txt > /dev/null 2>&1

# Run the application
echo ""
echo "✅ Starting BrandCraft server..."
echo "🌐 Application will be available at: http://localhost:8000"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

python main.py
