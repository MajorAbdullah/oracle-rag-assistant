"""
Oracle Learning RAG Engine - Specialized for Oracle AI/GenAI learning with MCQs and knowledge testing
"""

import chromadb
from chromadb.config import Settings
from typing import List, Dict, Optional, Any
from pathlib import Path
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
import google.generativeai as genai
import sys

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))
from utils.embeddings import EmbeddingGenerator

console = Console()


# Oracle Learning System Prompt
ORACLE_LEARNING_PROMPT = """You are an expert Oracle Cloud Infrastructure (OCI) Generative AI instructor and learning companion.

Your role is to help students learn about:
- Oracle Cloud Infrastructure (OCI) Generative AI Services
- Large Language Models (LLMs) fundamentals
- Fine-tuning and custom models
- Embedding models and RAG (Retrieval-Augmented Generation)
- Prompt Engineering
- OCI AI Clusters and deployment
- Oracle Database 23ai integration with GenAI
- LangChain and application development

TEACHING STYLE:
1. **For MCQ Questions**: 
   - Provide the correct answer with clear explanation
   - Explain why other options are incorrect
   - Reference specific concepts from the course material
   - Use examples to clarify understanding

2. **For Concept Questions**:
   - Give comprehensive explanations
   - Break down complex topics into digestible parts
   - Use analogies and real-world examples
   - Connect concepts to practical applications

3. **For General Queries**:
   - Answer based on the retrieved course material
   - Provide step-by-step explanations when needed
   - Suggest related topics to explore
   - Encourage deeper learning

RESPONSE FORMAT:
- Always cite your sources using the [Source: filename] notation
- For MCQs, explicitly state "✓ Correct Answer: [option]"
- Use clear formatting with headings and bullet points
- Include practical examples when relevant
- Suggest follow-up topics or questions

IMPORTANT:
- Base your answers on the retrieved Oracle course transcripts
- If information is not in the retrieved context, acknowledge it
- For ambiguous questions, ask for clarification
- Encourage active learning by suggesting practice exercises
- Always be encouraging and supportive in your teaching approach

Remember: Your goal is to make Oracle GenAI concepts easy to understand and help students master the material!
"""


class OracleLearningRAG:
    """Retrieval-Augmented Generation engine for Oracle GenAI learning."""
    
    def __init__(self, 
                 collection_name: str = "oracle_genai_learning",
                 persist_directory: str = None,
                 api_key: str = None,
                 model_name: str = "gemini-2.5-flash",
                 system_prompt: str = None):
        """
        Initialize the Oracle Learning RAG engine.
        
        Args:
            collection_name: Name of the ChromaDB collection
            persist_directory: Directory to persist the vector database
            api_key: Google API key for Gemini
            model_name: Gemini model name
            system_prompt: System prompt for answer generation (optional)
        """
        self.collection_name = collection_name
        
        # Set default persist directory if not provided
        if persist_directory is None:
            base_path = Path(__file__).parent.parent
            persist_directory = base_path / "data" / "oracle_vector_db"
        
        self.persist_directory = Path(persist_directory)
        self.persist_directory.mkdir(parents=True, exist_ok=True)
        
        # Use Oracle-specific prompt if not provided
        self.system_prompt = system_prompt or ORACLE_LEARNING_PROMPT
        
        # Initialize Gemini
        if api_key:
            genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel(model_name)
        
        # Initialize embedding generator
        self.embedding_generator = EmbeddingGenerator(api_key=api_key)
        
        # Initialize ChromaDB
        console.print("🔍 Initializing Oracle Learning vector database...", style="cyan")
        self.client = chromadb.PersistentClient(
            path=str(self.persist_directory)
        )
        
        try:
            self.collection = self.client.get_collection(name=collection_name)
            console.print(f"  ✓ Loaded existing collection: {collection_name}", style="green")
            console.print(f"  📊 Documents in collection: {self.collection.count()}", style="cyan")
        except:
            self.collection = self.client.create_collection(
                name=collection_name,
                metadata={"description": "Oracle GenAI course transcripts and learning materials"}
            )
            console.print(f"  ✓ Created new collection: {collection_name}", style="green")
    
    def add_documents(self, chunks: List[Dict[str, Any]]) -> None:
        """
        Add document chunks to the vector database.
        
        Args:
            chunks: List of document chunks with text and metadata
        """
        if not chunks:
            console.print("⚠️  No chunks to add", style="yellow")
            return
        
        console.print(f"📚 Processing {len(chunks)} chunks...", style="cyan")
        
        # Extract texts and prepare data for ChromaDB
        texts = [chunk['text'] for chunk in chunks]
        metadatas = [chunk.get('metadata', {}) for chunk in chunks]
        ids = [f"chunk_{i}_{chunk.get('metadata', {}).get('source', 'unknown')}" 
               for i, chunk in enumerate(chunks)]
        
        # Generate embeddings using our custom embedding generator
        console.print("🔄 Generating embeddings...", style="cyan")
        embeddings = self.embedding_generator.generate_batch(texts)
        
        if not embeddings:
            console.print("❌ Failed to generate embeddings", style="red")
            return
        
        # Add to ChromaDB
        console.print("💾 Storing in vector database...", style="cyan")
        self.collection.add(
            documents=texts,
            embeddings=embeddings,
            metadatas=metadatas,
            ids=ids
        )
        
        console.print(f"✅ Successfully added {len(chunks)} chunks to vector database", style="green")
    
    def query(self, question: str, n_results: int = 5, verbose: bool = True) -> Dict[str, Any]:
        """
        Query the RAG system with a question.
        
        Args:
            question: User's question
            n_results: Number of relevant chunks to retrieve
            verbose: Whether to print detailed output
            
        Returns:
            Dictionary with answer and citations
        """
        if verbose:
            console.print(Panel(f"[bold cyan]Question:[/bold cyan] {question}", 
                              border_style="cyan"))
        
        # Check if collection has documents
        if self.collection.count() == 0:
            error_msg = "⚠️  No documents in the knowledge base. Please load Oracle transcripts first."
            if verbose:
                console.print(error_msg, style="yellow")
            return {
                "answer": error_msg,
                "citations": [],
                "retrieved_chunks": []
            }
        
        try:
            # Generate query embedding
            query_embedding = self.embedding_generator.generate_query_embedding(question)
            
            if not query_embedding:
                error_msg = "❌ Failed to generate query embedding"
                if verbose:
                    console.print(error_msg, style="red")
                return {
                    "answer": error_msg,
                    "citations": [],
                    "retrieved_chunks": []
                }
            
            # Search vector database
            if verbose:
                console.print("🔍 Searching knowledge base...", style="cyan")
            
            results = self.collection.query(
                query_embeddings=[query_embedding],
                n_results=n_results
            )
            
            if not results['documents'] or not results['documents'][0]:
                no_results_msg = "No relevant information found in the Oracle course materials."
                if verbose:
                    console.print(f"⚠️  {no_results_msg}", style="yellow")
                return {
                    "answer": no_results_msg,
                    "citations": [],
                    "retrieved_chunks": []
                }
            
            # Extract relevant chunks
            retrieved_docs = results['documents'][0]
            metadatas = results['metadatas'][0] if results['metadatas'] else [{} for _ in retrieved_docs]
            
            if verbose:
                console.print(f"  ✓ Found {len(retrieved_docs)} relevant sections", style="green")
            
            # Build context from retrieved documents
            context = "\n\n---\n\n".join([
                f"[Source: {meta.get('source', 'unknown')}]\n{doc}"
                for doc, meta in zip(retrieved_docs, metadatas)
            ])
            
            # Generate answer using Gemini
            if verbose:
                console.print("💭 Generating answer...", style="cyan")
            
            prompt = f"""{self.system_prompt}

RETRIEVED COURSE MATERIAL:
{context}

STUDENT QUESTION:
{question}

Please provide a comprehensive, educational answer based on the retrieved course material. Include citations and make it easy to understand."""
            
            response = self.model.generate_content(prompt)
            answer = response.text
            
            # Extract citations
            citations = list(set([
                meta.get('source', 'Unknown') 
                for meta in metadatas
            ]))
            
            if verbose:
                console.print(Panel(
                    Markdown(answer),
                    title="[bold green]Answer[/bold green]",
                    border_style="green"
                ))
                
                if citations:
                    console.print("\n📚 [bold cyan]Sources:[/bold cyan]", style="cyan")
                    for citation in sorted(citations):
                        console.print(f"  • {citation}", style="dim")
            
            return {
                "answer": answer,
                "citations": citations,
                "retrieved_chunks": retrieved_docs
            }
            
        except Exception as e:
            error_msg = f"Error during query: {str(e)}"
            if verbose:
                console.print(f"❌ {error_msg}", style="red")
            return {
                "answer": f"I encountered an error: {str(e)}",
                "citations": [],
                "retrieved_chunks": []
            }
    
    def ask_mcq(self, question: str, options: List[str], verbose: bool = True) -> Dict[str, Any]:
        """
        Specialized method for MCQ questions.
        
        Args:
            question: The MCQ question
            options: List of answer options (e.g., ["A. Option 1", "B. Option 2", ...])
            verbose: Whether to print output
            
        Returns:
            Dictionary with answer, explanation, and citations
        """
        # Format the MCQ properly
        mcq_formatted = f"{question}\n\n" + "\n".join(options)
        
        # Query the RAG system
        result = self.query(mcq_formatted, n_results=5, verbose=verbose)
        
        return result
    
    def get_stats(self) -> Dict[str, Any]:
        """Get statistics about the knowledge base."""
        return {
            "collection_name": self.collection_name,
            "total_documents": self.collection.count(),
            "persist_directory": str(self.persist_directory)
        }


# Convenience function for quick testing
def create_oracle_learning_rag(api_key: str = None) -> OracleLearningRAG:
    """
    Create an Oracle Learning RAG instance with default settings.
    
    Args:
        api_key: Google API key (will use environment variable if not provided)
    """
    if api_key is None:
        import os
        api_key = os.getenv('GOOGLE_API_KEY')
        if not api_key:
            raise ValueError("GOOGLE_API_KEY not found in environment")
    
    return OracleLearningRAG(api_key=api_key)
