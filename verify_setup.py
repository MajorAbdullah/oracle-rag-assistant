#!/usr/bin/env python3
"""
Oracle RAG Assistant - Setup Verification Script
Checks if the environment is properly configured
"""

import sys
from pathlib import Path
import importlib.util

def check_mark(success):
    return "✅" if success else "❌"

def check_python_version():
    """Check if Python version is 3.9 or higher"""
    version = sys.version_info
    success = version.major == 3 and version.minor >= 9
    print(f"{check_mark(success)} Python {version.major}.{version.minor}.{version.micro}")
    return success

def check_dependencies():
    """Check if required packages are installed"""
    required = [
        'streamlit',
        'google.generativeai',
        'chromadb',
        'PIL',
        'rich',
        'dotenv'
    ]
    
    all_installed = True
    for package in required:
        try:
            if package == 'PIL':
                spec = importlib.util.find_spec('PIL')
            elif package == 'dotenv':
                spec = importlib.util.find_spec('dotenv')
            else:
                spec = importlib.util.find_spec(package)
            
            installed = spec is not None
            all_installed = all_installed and installed
            print(f"{check_mark(installed)} {package}")
        except Exception:
            print(f"❌ {package}")
            all_installed = False
    
    return all_installed

def check_env_file():
    """Check if .env file exists"""
    env_file = Path('.env')
    exists = env_file.exists()
    print(f"{check_mark(exists)} .env file")
    
    if exists:
        # Check if API key is set
        with open(env_file) as f:
            content = f.read()
            has_key = 'GOOGLE_API_KEY' in content and 'your-google-api-key-here' not in content
            print(f"{check_mark(has_key)} GOOGLE_API_KEY configured")
            return has_key
    return False

def check_transcripts():
    """Check if transcript files exist"""
    transcripts_dir = Path('data/oracle_transcripts')
    
    if not transcripts_dir.exists():
        print(f"❌ Transcripts directory not found")
        return False
    
    txt_files = list(transcripts_dir.glob('*.txt'))
    has_files = len(txt_files) > 0
    
    print(f"{check_mark(has_files)} Transcript files ({len(txt_files)} found)")
    return has_files

def check_vector_db():
    """Check if vector database exists"""
    vector_db = Path('data/oracle_vector_db')
    exists = vector_db.exists() and any(vector_db.iterdir())
    print(f"{check_mark(exists)} Vector database")
    
    if not exists:
        print("   ℹ️  Run 'python setup_oracle_kb.py' to build the knowledge base")
    
    return exists

def main():
    print("=" * 60)
    print("🔍 Oracle RAG Assistant - Setup Verification")
    print("=" * 60)
    print()
    
    checks = {
        "Python Version": check_python_version(),
        "Dependencies": check_dependencies(),
        "Environment": check_env_file(),
        "Transcripts": check_transcripts(),
        "Knowledge Base": check_vector_db()
    }
    
    print()
    print("=" * 60)
    
    all_passed = all(checks.values())
    
    if all_passed:
        print("✅ All checks passed! You're ready to go!")
        print()
        print("Start the app with:")
        print("  streamlit run oracle_learning_ui.py")
        print()
        print("Or use the quick start script:")
        print("  ./start.sh")
    else:
        print("⚠️  Some checks failed. Please fix the issues above.")
        print()
        print("Setup steps:")
        if not checks["Dependencies"]:
            print("  1. pip install -r requirements.txt")
        if not checks["Environment"]:
            print("  2. Create .env file and add GOOGLE_API_KEY")
        if not checks["Transcripts"]:
            print("  3. Add transcript files to data/oracle_transcripts/")
        if not checks["Knowledge Base"]:
            print("  4. python setup_oracle_kb.py")
    
    print("=" * 60)
    
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())
