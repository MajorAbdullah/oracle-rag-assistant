# Oracle GenAI Course Transcripts

Place your Oracle GenAI course transcript files (`.txt` format) in this directory.

## Example Structure:

```
oracle_transcripts/
├── Chat Models.txt
├── Demo RAG with Oracle Database 23ai.txt
├── Embedding Models.txt
├── Fine-tuning configuration.txt
├── Introduction to Large Language Models.txt
├── OCI Generative AI.txt
├── Prompt Engineering.txt
├── Retrieval Augmented Generation.txt
└── ... (more transcript files)
```

## File Format:

- Plain text files (`.txt`)
- UTF-8 encoding
- One file per topic/module
- Clear, readable text

## After Adding Files:

Run the setup script to build the knowledge base:

```bash
python setup_oracle_kb.py
```

This will:
1. Read all transcript files
2. Chunk them into manageable pieces
3. Generate embeddings
4. Create a searchable vector database
