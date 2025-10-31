#!/bin/bash

# Oracle RAG Assistant - Quick Start Script

echo "🚀 Oracle RAG Assistant - Quick Start"
echo "======================================"
echo ""

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv .venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source .venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -q --upgrade pip
pip install -q -r requirements.txt

# Check for .env file
if [ ! -f ".env" ]; then
    echo ""
    echo "⚠️  .env file not found!"
    echo "📝 Creating .env from example..."
    cp .env.example .env
    echo ""
    echo "⚡ IMPORTANT: Edit .env file and add your GOOGLE_API_KEY"
    echo "   Get your key from: https://makersuite.google.com/app/apikey"
    echo ""
    read -p "Press Enter to continue after setting your API key..."
fi

# Check if knowledge base exists
if [ ! -d "data/oracle_vector_db/chroma.sqlite3" ]; then
    echo ""
    echo "📚 Knowledge base not found."
    echo "   Make sure to add transcript files to data/oracle_transcripts/"
    echo ""
    read -p "Do you want to build the knowledge base now? (y/n) " -n 1 -r
    echo ""
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo "🔨 Building knowledge base..."
        python setup_oracle_kb.py
    fi
fi

echo ""
echo "✅ Setup complete!"
echo ""
echo "🌐 Starting Streamlit app..."
echo "   Access the app at: http://localhost:8501"
echo ""

streamlit run oracle_learning_ui.py
