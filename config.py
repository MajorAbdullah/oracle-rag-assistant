"""
Configuration file for Oracle RAG Assistant
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# API Keys - Load from Streamlit secrets (for cloud) or environment variables (for local)
try:
    import streamlit as st
    GOOGLE_API_KEY = st.secrets.get("GOOGLE_API_KEY", os.getenv('GOOGLE_API_KEY', ''))
except (ImportError, FileNotFoundError):
    # Running locally without Streamlit or secrets file
    GOOGLE_API_KEY = os.getenv('GOOGLE_API_KEY', '')

# Verify API key is set
if not GOOGLE_API_KEY:
    raise ValueError(
        "GOOGLE_API_KEY not found in environment variables.\n"
        "Please set it using: export GOOGLE_API_KEY='your-api-key-here'\n"
        "Or create a .env file with: GOOGLE_API_KEY=your-api-key-here"
    )

# Project paths
BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
TRANSCRIPTS_DIR = DATA_DIR / "oracle_transcripts"
VECTOR_DB_DIR = DATA_DIR / "oracle_vector_db"

# Model configuration
GEMINI_MODEL = "gemini-2.5-flash"
GEMINI_VISION_MODEL = "gemini-2.5-flash"
EMBEDDING_MODEL = "models/embedding-001"

# RAG Configuration
COLLECTION_NAME = "oracle_genai_learning"
CHUNK_SIZE = 800
CHUNK_OVERLAP = 200
DEFAULT_N_RESULTS = 5

# Ensure directories exist
DATA_DIR.mkdir(exist_ok=True)
TRANSCRIPTS_DIR.mkdir(exist_ok=True)
VECTOR_DB_DIR.mkdir(exist_ok=True)
