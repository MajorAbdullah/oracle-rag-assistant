#!/usr/bin/env python3
"""
Oracle Transcripts Processor - Load and chunk Oracle GenAI course transcripts
"""

from pathlib import Path
from typing import List, Dict, Any
from rich.console import Console
from rich.progress import track
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))
from modules.oracle_learning_rag import OracleLearningRAG
from config import GOOGLE_API_KEY

console = Console()


def load_oracle_transcripts(transcripts_dir: Path) -> List[Dict[str, Any]]:
    """
    Load all Oracle transcript files from the directory.
    
    Args:
        transcripts_dir: Path to oracle_transcripts directory
        
    Returns:
        List of document chunks with metadata
    """
    if not transcripts_dir.exists():
        console.print(f"❌ Directory not found: {transcripts_dir}", style="red")
        return []
    
    txt_files = list(transcripts_dir.glob("*.txt"))
    
    if not txt_files:
        console.print(f"⚠️  No .txt files found in {transcripts_dir}", style="yellow")
        return []
    
    console.print(f"\n📚 Found {len(txt_files)} Oracle transcript files", style="cyan")
    
    all_chunks = []
    
    for file_path in track(txt_files, description="Loading transcripts..."):
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read().strip()
            
            if not content:
                console.print(f"  ⚠️  Skipping empty file: {file_path.name}", style="yellow")
                continue
            
            # Chunk the content (split by paragraphs or every ~500 chars for better retrieval)
            chunks = chunk_text(content, file_path.name)
            all_chunks.extend(chunks)
            
            console.print(f"  ✓ Loaded {file_path.name}: {len(chunks)} chunks", style="green")
            
        except Exception as e:
            console.print(f"  ❌ Error loading {file_path.name}: {e}", style="red")
    
    console.print(f"\n✅ Total chunks created: {len(all_chunks)}", style="green")
    return all_chunks


def chunk_text(text: str, source_file: str, chunk_size: int = 800, overlap: int = 200) -> List[Dict[str, Any]]:
    """
    Split text into overlapping chunks for better retrieval.
    
    Args:
        text: The text to chunk
        source_file: Source filename for metadata
        chunk_size: Target size of each chunk (characters)
        overlap: Number of characters to overlap between chunks
        
    Returns:
        List of chunks with metadata
    """
    # Split by paragraphs first
    paragraphs = [p.strip() for p in text.split('\n\n') if p.strip()]
    
    chunks = []
    current_chunk = ""
    
    for paragraph in paragraphs:
        # If adding this paragraph doesn't exceed chunk_size, add it
        if len(current_chunk) + len(paragraph) < chunk_size:
            current_chunk += "\n\n" + paragraph if current_chunk else paragraph
        else:
            # Save current chunk if it has content
            if current_chunk:
                chunks.append({
                    'text': current_chunk.strip(),
                    'metadata': {
                        'source': source_file,
                        'chunk_size': len(current_chunk)
                    }
                })
            
            # Start new chunk with overlap
            if len(paragraph) > chunk_size:
                # If paragraph itself is too long, split it
                words = paragraph.split()
                temp_chunk = ""
                for word in words:
                    if len(temp_chunk) + len(word) < chunk_size:
                        temp_chunk += " " + word if temp_chunk else word
                    else:
                        if temp_chunk:
                            chunks.append({
                                'text': temp_chunk.strip(),
                                'metadata': {
                                    'source': source_file,
                                    'chunk_size': len(temp_chunk)
                                }
                            })
                        temp_chunk = word
                current_chunk = temp_chunk
            else:
                current_chunk = paragraph
    
    # Add the last chunk
    if current_chunk:
        chunks.append({
            'text': current_chunk.strip(),
            'metadata': {
                'source': source_file,
                'chunk_size': len(current_chunk)
            }
        })
    
    return chunks


def setup_oracle_knowledge_base():
    """
    Main setup function to load Oracle transcripts and create vector database.
    """
    console.print("\n" + "="*70, style="cyan")
    console.print("🎓 Oracle GenAI Learning Knowledge Base Setup", style="bold cyan")
    console.print("="*70 + "\n", style="cyan")
    
    # Define paths
    base_dir = Path(__file__).parent
    transcripts_dir = base_dir / "data" / "oracle_transcripts"
    
    console.print(f"📁 Transcripts directory: {transcripts_dir}\n", style="cyan")
    
    # Load transcripts
    chunks = load_oracle_transcripts(transcripts_dir)
    
    if not chunks:
        console.print("\n❌ No chunks to process. Exiting.", style="red")
        return
    
    console.print(f"\n🔧 Initializing Oracle Learning RAG engine...\n", style="cyan")
    
    # Initialize RAG engine
    try:
        rag = OracleLearningRAG(api_key=GOOGLE_API_KEY)
    except Exception as e:
        console.print(f"❌ Failed to initialize RAG engine: {e}", style="red")
        return
    
    # Add documents to vector database
    console.print("\n💾 Adding documents to vector database...\n", style="cyan")
    rag.add_documents(chunks)
    
    # Show stats
    stats = rag.get_stats()
    console.print("\n" + "="*70, style="green")
    console.print("✅ Knowledge Base Setup Complete!", style="bold green")
    console.print("="*70, style="green")
    console.print(f"\n📊 Statistics:", style="cyan")
    console.print(f"  • Collection: {stats['collection_name']}", style="white")
    console.print(f"  • Total Documents: {stats['total_documents']}", style="white")
    console.print(f"  • Storage: {stats['persist_directory']}\n", style="white")
    
    console.print("🚀 You can now use the Oracle Learning Assistant!", style="green")
    console.print("   Run: python oracle_learning_assistant.py\n", style="cyan")


if __name__ == "__main__":
    setup_oracle_knowledge_base()
