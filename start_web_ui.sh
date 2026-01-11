#!/bin/bash

# Startup script for Agentic Workflow Web UI

echo "=================================================="
echo "  Agentic Workflow System - Web UI Launcher"
echo "=================================================="
echo ""

# Check if .env file exists
if [ ! -f .env ]; then
    echo "⚠️  Warning: .env file not found!"
    echo "   Please create a .env file with your OPENAI_API_KEY"
    echo ""
    echo "   Example:"
    echo "   OPENAI_API_KEY=your_api_key_here"
    echo ""
    exit 1
fi

# Check if virtual environment exists
if [ ! -d "venv" ] && [ ! -d "env" ]; then
    echo "📦 No virtual environment found. Creating one..."
    python3 -m venv venv
    echo "✓ Virtual environment created"
    echo ""
fi

# Activate virtual environment
if [ -d "venv" ]; then
    echo "🔧 Activating virtual environment..."
    source venv/bin/activate
elif [ -d "env" ]; then
    echo "🔧 Activating virtual environment..."
    source env/bin/activate
fi

# Install/upgrade dependencies
echo "📦 Installing dependencies..."
pip install -q -r requirements.txt
echo "✓ Dependencies installed"
echo ""

# Create necessary directories
mkdir -p uploads outputs

# Start the Flask app
echo "🚀 Starting web application..."
echo "=================================================="
echo ""
echo "  Access the UI at: http://localhost:5000"
echo ""
echo "  Press Ctrl+C to stop the server"
echo ""
echo "=================================================="
echo ""

python app.py

